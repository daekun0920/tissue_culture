import uuid
from django.db import models

class ContainerStatus(models.TextChoices):
    UNREGISTERED = 'UNREGISTERED', 'Unregistered'
    EMPTY = 'EMPTY', 'Empty'
    HAS_MEDIA = 'HAS_MEDIA', 'Has Media'
    HAS_CULTURE = 'HAS_CULTURE', 'Has Culture'
    DISCARDED = 'DISCARDED', 'Discarded'

class ContainerType(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    name = models.CharField(max_length=50)  # e.g., "Mason Jar 500ml"
    is_vented = models.BooleanField(default=False)
    material = models.CharField(max_length=50)  # "Glass", "Plastic"

    def __str__(self):
        return self.name

class MediaRecipe(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    name = models.CharField(max_length=100) # e.g., "MEA Agar"
    ingredients = models.TextField() 
    sterilization_protocol = models.TextField()

    def __str__(self):
        return self.name

class MediaBatch(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    recipe = models.ForeignKey(MediaRecipe, on_delete=models.PROTECT)
    prep_date = models.DateTimeField(auto_now_add=True)
    batch_code = models.CharField(max_length=50) # e.g., "BATCH-A-100"
    notes = models.TextField(blank=True)

class Culture(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    name = models.CharField(max_length=100) # e.g., "Lion's Mane Clone A"
    species = models.CharField(max_length=100)
    origin_date = models.DateField(null=True, blank=True)
    notes = models.TextField(blank=True)

    def __str__(self):
        return self.name

class Container(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    qr_code = models.CharField(max_length=100, unique=True)
    status = models.CharField(
        max_length=20,
        choices=ContainerStatus.choices,
        default=ContainerStatus.UNREGISTERED
    )
    
    # Relationships
    type = models.ForeignKey(ContainerType, on_delete=models.SET_NULL, null=True, blank=True)
    media_batch = models.ForeignKey(MediaBatch, on_delete=models.SET_NULL, null=True, blank=True)
    culture = models.ForeignKey(Culture, on_delete=models.SET_NULL, null=True, blank=True)
    
    # Lineage (Recursive relationship)
    parents = models.ManyToManyField('self', symmetrical=False, related_name='children', blank=True)
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.qr_code} ({self.status})"