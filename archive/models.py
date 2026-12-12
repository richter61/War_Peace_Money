from django.conf import settings
from django.db import models

class Person(models.Model):
    first_name = models.CharField(max_length=200, blank = True, null = True)
    middle_name = models.CharField(max_length=200, blank = True, null = True)
    label = models.CharField(max_length=200, blank = True, null = True)
    last_name = models.CharField(max_length=200, blank=True, null = True)
    born = models.DateField(blank= True, null=True)
    died = models.DateField(blank= True, null=True)
    source = models.CharField(max_length=200, blank=True, null = True)
    image = models.URLField(blank=True, null = True)
    description = models.CharField(max_length=200, blank=True, null = True)
    
    def __str__(self):
        fullName = self.first_name + " " + self.last_name
        return fullName

class Event(models.Model):
    name = models.CharField(max_length=200)
    label = models.CharField(max_length=200, blank = True, null = True)
    start_date = models.DateField(blank= True, null = True)
    end_date = models.DateField(blank= True, null = True)
    religion = models.BooleanField(default = False)
    capitalism = models.BooleanField(default = False)
    source = models.CharField(max_length=200, blank=True, null = True)
    image = models.URLField(blank=True, null = True)
    description = models.CharField(max_length=200, blank = True, null = True)
    
    def __str__(self):
        return self.name

class Concept(models.Model):
    name = models.CharField(max_length=200, unique = True)
    label = models.CharField(max_length=200, blank = True, null = True)
    religion = models.BooleanField(default = False)
    capitalism = models.BooleanField(default = False)
    image = models.URLField(blank=True, null = True)
    description = models.CharField(max_length=200, blank = True, null = True)
    
    def __str__(self):
        return self.name

class Organization(models.Model):
    name = models.CharField(max_length=200, unique = True, null = True)
    label = models.CharField(max_length=200, blank = True, null = True)
    denomination = models.BooleanField(default = False)
    religion = models.BooleanField(default = False)
    capitalism = models.BooleanField(default = False)
    founded = models.DateField(blank= True, null = True)
    ended = models.DateField(blank = True, null = True)
    source = models.CharField(max_length=200, blank = True, null = True)
    image = models.URLField(blank=True, null = True)
    description = models.CharField(max_length=200, blank = True, null = True)
    
    def __str__(self):
        return self.name

ARCHIVE_LOCTAION_CHOICES = {
    "B1F1" : "B1F1", 
    "B1F2" : "B1F2", 
    "B1F3" : "B1F3", 
    "B1F4" : "B1F4", 
    "B1F5" : "B1F5", 
    "B1F6" : "B1F6", 
    "B1F7" : "B1F7", 
    "B1F8" : "B1F8", 
    "B1F9" : "B1F9", 
    "B1F10" : "B1F10", 
    "B1F11" : "B1F11", 
    "B1F12" : "B1F12", 
    "B1F13" : "B1F13", 
    "B1F14" : "B1F14", 
    "B1F15" : "B1F15", 
    "B1F16" : "B1F16", 
    "B1F17" : "B1F17", 
    "B1F18" : "B1F18", 
    "B1F19" : "B1F19", 
    "B1F20" : "B1F20", 
    "B1F21" : "B1F21", 
    "B1F22" : "B1F22", 
    "B1F23" : "B1F23", 
    "B1F24" : "B1F24", 
    "B1F25" : "B1F25", 
    "B1F26" : "B1F26", 
    "B1F27" : "B1F27", 
    "B2F1" : "B2F1", 
    "B2F2" : "B2F2", 
    "B2F3" : "B2F3", 
    "B2F4" : "B2F4", 
    "B2F5" : "B2F5", 
    "B2F6" : "B2F6", 
    "B2F7" : "B2F7", 
    "B2F8" : "B2F8", 
    "B2F9" : "B2F9", 
    "B2F10" : "B2F10", 
    "B2F11" : "B2F11", 
    "B2F12" : "B2F12", 
    "B2F13" : "B2F13", 
    "B2F14" : "B2F14", 
    "B2F15" : "B2F15", 
    "B2F16" : "B2F16", 
    "B2F17" : "B2F17", 
    "B2F18" : "B2F18", 
    "B2F19" : "B2F19", 
    "B2F20" : "B2F20", 
    "B2F21" : "B2F21", 
    "B2F22" : "B2F22", 
    "B2F23" : "B2F23", 
    "B2F24" : "B2F24", 
    "B3F1" : "B3F1", 
    "B3F2" : "B3F2", 
    "B3F3" : "B3F3", 
    "B3F4" : "B3F4", 
    "B3F5" : "B3F5", 
    "B3F6" : "B3F6", 
    "B3F7" : "B3F7", 
    "B3F8" : "B3F8", 
    "B3F9" : "B3F9", 
    "B3F10" : "B3F10", 
    "B3F11" : "B3F11", 
    "B3F12" : "B3F12", 
    "B3F13" : "B3F13", 
    "B3F14" : "B3F14", 
    "B3F15" : "B3F15", 
    "B3F16" : "B3F16", 
    "B3F17" : "B3F17", 
    "B3F18" : "B3F18", 
    "B3F19" : "B3F19", 
    "B3F20" : "B3F20", 
    "B4F1" : "B4F1", 
    "B4F2" : "B4F2", 
    "B4F3" : "B4F3", 
    "B4F4" : "B4F4", 
    "B4F5" : "B4F5", 
    "B4F6" : "B4F6", 
    "B4F7" : "B4F7", 
    "B4F8" : "B4F8", 
    "B4F9" : "B4F9", 
    "B4F10" : "B4F10", 
    "B4F11" : "B4F11", 
    "B4F12" : "B4F12", 
    "B4F13" : "B4F13", 
    "B4F14" : "B4F14", 
    "B4F15" : "B4F15", 
    "B4F16" : "B4F16", 
    "B4F17" : "B4F17", 
    "B4F18" : "B4F18", 
    "B4F19" : "B4F19", 
    "B4F20" : "B4F20", 
    "B4F21" : "B4F21", 
    "B4F22" : "B4F22", 
    "B4F23" : "B4F23", 
    "B4F24" : "B4F24", 
    "B4F25" : "B4F25", 
    "B4F26" : "B4F26", 
    "B4F27" : "B4F27", 
    "B4F28" : "B4F28", 
    "B5F1" : "B5F1", 
    "B5F2" : "B5F2", 
    "B5F3" : "B5F3", 
    "B5F4" : "B5F4", 
    "B5F5" : "B5F5", 
    "B5F6" : "B5F6", 
    "B5F7" : "B5F7", 
    "B5F8" : "B5F8", 
    "B5F9" : "B5F9", 
    "B5F10" : "B5F10", 
    "B5F11" : "B5F11", 
    "B5F12" : "B5F12", 
    "B5F13" : "B5F13", 
    "B5F14" : "B5F14", 
    "B5F15" : "B5F15", 
    "B5F16" : "B5F16", 
    "B5F17" : "B5F17", 
    "B5F18" : "B5F18", 
    "B5F19" : "B5F19", 
    "B5F20" : "B5F20", 
    "B6F1" : "B6F1", 
    "B6F2" : "B6F2", 
    "B6F3" : "B6F3", 
    "B6F4" : "B6F4", 
    "B6F5" : "B6F5", 
    "B6F6" : "B6F6", 
    "B6F7" : "B6F7", 
    "B6F8" : "B6F8", 
    "B6F9" : "B6F9", 
    "B6F10" : "B6F10", 
    "B6F11" : "B6F11", 
    "B6F12" : "B6F12", 
    "B6F13" : "B6F13", 
    "B6F14" : "B6F14", 
    "B6F15" : "B6F15", 
    "B6F16" : "B6F16", 
    "B7F1" : "B7F1", 
    "B7F2" : "B7F2", 
    "B7F3" : "B7F3", 
    "B7F4" : "B7F4", 
    "B7F5" : "B7F5", 
    "B7F6" : "B7F6", 
    "B7F7" : "B7F7", 
    "B7F8" : "B7F8", 
    "B7F9" : "B7F9", 
    "B7F10" : "B7F10", 
    "B7F11" : "B7F11", 
    "B7F12" : "B7F12", 
    "B8F1" : "B8F1", 
    "B8F2" : "B8F2", 
    "B8F3" : "B8F3", 
    "B8F4" : "B8F4", 
    "B8F5" : "B8F5", 
    "B8F6" : "B8F6", 
    "B8F7" : "B8F7", 
    "B8F8" : "B8F8", 
    "B8F9" : "B8F9", 
    "B8F10" : "B8F10", 
    "B8F11" : "B8F11", 
    "B8F12" : "B8F12", 
    "B8F13" : "B8F13", 
    "B8F14" : "B8F14", 
    "B8F15" : "B8F15", 
    "B8F16" : "B8F16", 
    "B8F17" : "B8F17", 
    "B8F18" : "B8F18", 
    "B8F19" : "B8F19", 
    "B8F20" : "B8F20", 
    "B8F21" : "B8F21", 
    "B8F22" : "B8F22", 
    "B8F23" : "B8F23", 
    "B8F24" : "B8F24", 
    "B8F25" : "B8F25", 
    "B8F26" : "B8F26", 
    "B9F1" : "B9F1", 
    "B9F2" : "B9F2", 
    "B9F3" : "B9F3", 
    "B9F4" : "B9F4", 
    "B9F5" : "B9F5", 
    "B9F6" : "B9F6", 
    "B9F7" : "B9F7", 
    "B9F8" : "B9F8", 
    "B9F9" : "B9F9", 
    "B9F10" : "B9F10", 
    "B9F11" : "B9F11", 
    "B9F12" : "B9F12", 
    "B9F13" : "B9F13", 
    "B9F14" : "B9F14", 
    "B9F15" : "B9F15", 
    "B9F16" : "B9F16", 
    "B9F17" : "B9F17", 
    "B9F18" : "B9F18", 
    "B9F19" : "B9F19", 
    "B9F20" : "B9F20", 
    "B9F21" : "B9F21", 
    "B9F22" : "B9F22", 
    "B9F23" : "B9F23", 
    "B9F24" : "B9F24", 
    "B9F25" : "B9F25", 
    "B9F26" : "B9F26", 
    "B9F27" : "B9F27", 
    "B9F28" : "B9F28", 
    "B9F29" : "B9F29", 
    "B10F1" : "B10F1", 
    "B10F2" : "B10F2", 
    "B10F3" : "B10F3", 
    "B10F4" : "B10F4", 
    "B10F5" : "B10F5", 
    "B10F6" : "B10F6", 
    "B10F7" : "B10F7", 
    "B10F8" : "B10F8", 
    "B10F9" : "B10F9", 
    "B10F10" : "B10F10", 
    "B10F11" : "B10F11", 
    "B10F12" : "B10F12", 
    "B10F13" : "B10F13", 
    "B10F14" : "B10F14", 
    "B10F15" : "B10F15", 
    "B10F16" : "B10F16", 
    "B10F17" : "B10F17", 
    "B10F18" : "B10F18", 
    "B10F19" : "B10F19", 
    "B10F20" : "B10F20", 
    "B11F1" : "B11F1", 
    "B11F2" : "B11F2", 
    "B11F3" : "B11F3", 
    "B11F4" : "B11F4", 
    "B11F5" : "B11F5", 
    "B11F6" : "B11F6", 
    "B11F7" : "B11F7", 
    "B11F8" : "B11F8", 
    "B11F9" : "B11F9", 
    "B11F10" : "B11F10", 
    "B11F11" : "B11F11", 
    "B11F12" : "B11F12", 
    "B11F13" : "B11F13", 
    "B11F14" : "B11F14", 
    "B11F15" : "B11F15", 
    "B11F16" : "B11F16", 
    "B11F17" : "B11F17", 
    "B11F18" : "B11F18", 
    "B11F19" : "B11F19", 
    "B11F20" : "B11F20", 
    "B11F21" : "B11F21", 
    "B11F22" : "B11F22", 
    "B11F23" : "B11F23", 
    "B12F1" : "B12F1", 
    "B12F2" : "B12F2", 
    "B12F3" : "B12F3", 
    "B12F4" : "B12F4", 
    "B12F5" : "B12F5", 
    "B12F6" : "B12F6", 
    "B12F7" : "B12F7", 
    "B12F8" : "B12F8", 
    "B12F9" : "B12F9", 
    "B12F10" : "B12F10", 
    "B12F11" : "B12F11", 
    "B12F12" : "B12F12", 
    "B12F14" : "B12F14", 
    "B12F15" : "B12F15", 
    "B12F16" : "B12F16", 
    "B12F17" : "B12F17", 
    "B12F18" : "B12F18", 
    "B12F19" : "B12F19", 
    "B12F20" : "B12F20", 
    "B12F21" : "B12F21", 
    "B13F1" : "B13F1", 
    "B13F2" : "B13F2", 
    "B13F3" : "B13F3", 
    "B13F4" : "B13F4", 
    "B13F5" : "B13F5", 
    "B13F6" : "B13F6", 
    "B13F7" : "B13F7", 
    "B13F8" : "B13F8", 
    "B13F9" : "B13F9", 
    "B13F10" : "B13F10", 
    "B13F11" : "B13F11", 
    "B13F12" : "B13F12", 
    "B13F13" : "B13F13", 
    "B13F14" : "B13F14", 
    "B13F15" : "B13F15", 
    "B13F16" : "B13F16", 
    "B13F17" : "B13F17", 
    "B13F18" : "B13F18", 
    "B13F19" : "B13F19", 
    "B13F20" : "B13F20", 
    "B13F21" : "B13F21", 
    "B13F22" : "B13F22", 
    "B13F23" : "B13F23", 
    "B13F24" : "B13F24", 
    "B13F25" : "B13F25", 
    "B13F26" : "B13F26", 
    "B13F27" : "B13F27", 
    "B13F28" : "B13F28", 
    "B13F29" : "B13F29", 
    "B13F30" : "B13F30", 
    "B13F31" : "B13F31", 
    "B13F32" : "B13F32", 
    "B14F1" : "B14F1", 
    "B14F2" : "B14F2", 
    "B14F3" : "B14F3", 
    "B14F4" : "B14F4", 
    "B14F5" : "B14F5", 
    "B14F6" : "B14F6", 
    "B14F7" : "B14F7", 
    "B14F8" : "B14F8", 
    "B14F9" : "B14F9", 
    "B14F10" : "B14F10", 
    "B14F11" : "B14F11", 
    "B14F12" : "B14F12", 
    "B14F13" : "B14F13", 
    "B14F14" : "B14F14", 
    "B14F15" : "B14F15", 
    "B14F16" : "B14F16", 
    "B14F17" : "B14F17", 
    "B14F18" : "B14F18", 
    "B14F19" : "B14F19", 
    "B14F20" : "B14F20", 
    "B14F21" : "B14F21", 
    "B15F1" : "B15F1", 
    "B15F2" : "B15F2", 
    "B15F3" : "B15F3", 
    "B15F4" : "B15F4", 
    "B15F5" : "B15F5", 
    "B15F6" : "B15F6", 
    "B15F7" : "B15F7", 
    "B15F8" : "B15F8", 
    "B15F9" : "B15F9", 
    "B15F10" : "B15F10", 
    "B15F11" : "B15F11", 
    "B15F12" : "B15F12", 
    "B15F13" : "B15F13", 
    "B15F14" : "B15F14", 
    "B15F15" : "B15F15", 
    "B15F16" : "B15F16", 
    "B15F17" : "B15F17", 
    "B15F18" : "B15F18", 
    "B15F19" : "B15F19", 
    "B16F1" : "B16F1", 
    "B16F2" : "B16F2", 
    "B16F3" : "B16F3", 
    "B16F4" : "B16F4", 
    "B16F5" : "B16F5", 
    "B16F6" : "B16F6", 
    "B16F7" : "B16F7", 
    "B16F8" : "B16F8", 
    "B16F9" : "B16F9", 
    "B16F10" : "B16F10", 
    "B16F11" : "B16F11", 
    "B16F12" : "B16F12", 
    "B16F13" : "B16F13", 
    "B16F14" : "B16F14", 
    "B16F15" : "B16F15", 
    "B16F16" : "B16F16", 
    "B16F17" : "B16F17", 
    "B16F18" : "B16F18", 
    "B17F1" : "B17F1", 
    "B17F2" : "B17F2", 
    "B17F3" : "B17F3", 
    "B17F4" : "B17F4", 
    "B17F5" : "B17F5", 
    "B17F6" : "B17F6", 
    "B17F7" : "B17F7", 
    "B17F8" : "B17F8", 
    "B17F9" : "B17F9", 
    "B17F10" : "B17F10", 
    "B17F11" : "B17F11", 
    "B17F12" : "B17F12", 
    "B17F13" : "B17F13", 
    "B17F14" : "B17F14", 
    "B17F15" : "B17F15", 
    "B17F16" : "B17F16", 
    "B17F17" : "B17F17", 
    "B17F18" : "B17F18", 
    "B17F19" : "B17F19", 
    "B18F1" : "B18F1", 
    "B18F2" : "B18F2", 
    "B18F3" : "B18F3", 
    "B18F4" : "B18F4", 
    "B18F5" : "B18F5", 
    "B18F6" : "B18F6", 
    "B18F7" : "B18F7", 
    "B18F8" : "B18F8", 
    "B18F9" : "B18F9", 
    "B18F10" : "B18F10", 
    "B18F11" : "B18F11", 
    "B18F12" : "B18F12", 
    "B18F13" : "B18F13", 
    "B18F14" : "B18F14", 
    "B18F15" : "B18F15", 
    "B18F16" : "B18F16", 
    "B18F17" : "B18F17", 
    "B18F18" : "B18F18", 
    "B18F19" : "B18F19", 
    "B18F20" : "B18F20", 
    "B18F21" : "B18F21", 
    "B18F22" : "B18F22", 
    "B18F23" : "B18F23", 
    "B18F24" : "B18F24", 
    "B19F1" : "B19F1", 
    "B19F2" : "B19F2", 
    "B19F3" : "B19F3", 
    "B19F4" : "B19F4", 
    "B19F5" : "B19F5", 
    "B19F6" : "B19F6", 
    "B19F7" : "B19F7", 
    "B19F8" : "B19F8", 
    "B19F9" : "B19F9", 
    "B19F10" : "B19F10", 
    "B19F11" : "B19F11", 
    "B19F12" : "B19F12", 
    "B19F13" : "B19F13", 
    "B19F14" : "B19F14", 
    "B19F15" : "B19F15", 
    "B19F16" : "B19F16", 
    "B19F17" : "B19F17", 
    "B19F18" : "B19F18", 
    "B19F19" : "B19F19", 
    "B19F20" : "B19F20", 
    "B19F21" : "B19F21", 
    "B19F22" : "B19F22", 
    "B19F23" : "B19F23", 
    "B20F1" : "B20F1", 
    "B20F2" : "B20F2", 
    "B20F3" : "B20F3", 
    "B20F4" : "B20F4", 
    "B20F5" : "B20F5", 
    "B20F6" : "B20F6", 
    "B20F7" : "B20F7", 
    "B20F8" : "B20F8", 
    "B20F9" : "B20F9", 
    "B20F10" : "B20F10", 
    "B20F11" : "B20F11", 
    "B20F12" : "B20F12", 
    "B20F13" : "B20F13", 
    "B20F14" : "B20F14", 
    "B20F15" : "B20F15", 
    "B20F16" : "B20F16", 
    "B20F17" : "B20F17", 
    "B20F18" : "B20F18", 
    "B20F19" : "B20F19", 
    "B20F20" : "B20F20", 
    "B20F21" : "B20F21", 
    "B20F22" : "B20F22", 
    "B20F23" : "B20F23", 
    "B20F24" : "B20F24", 
    "B21F1" : "B21F1", 
    "B21F2" : "B21F2", 
    "B21F3" : "B21F3", 
    "B21F4" : "B21F4", 
    "B21F5" : "B21F5", 
    "B21F6" : "B21F6", 
    "B21F7" : "B21F7", 
    "B21F8" : "B21F8", 
    "B21F9" : "B21F9", 
    "B21F10" : "B21F10", 
    "B21F11" : "B21F11", 
    "B21F12" : "B21F12", 
    "B21F13" : "B21F13", 
    "B21F14" : "B21F14", 
    "B21F15" : "B21F15", 
    "B21F16" : "B21F16", 
    "B21F17" : "B21F17", 
    "B21F18" : "B21F18", 
    "B21F19" : "B21F19", 
    "B21F20" : "B21F20", 
    "B21F21" : "B21F21", 
    "B22F1" : "B22F1", 
    "B22F2" : "B22F2", 
    "B22F3" : "B22F3", 
    "B22F4" : "B22F4", 
    "B22F5" : "B22F5", 
    "B22F6" : "B22F6", 
    "B22F7" : "B22F7", 
    "B22F8" : "B22F8", 
    "B22F9" : "B22F9", 
    "B22F10" : "B22F10", 
    "B22F11" : "B22F11", 
    "B22F12" : "B22F12", 
    "B22F13" : "B22F13", 
    "B22F14" : "B22F14", 
    "B22F15" : "B22F15", 
    "B22F16" : "B22F16", 
    "B22F17" : "B22F17", 
    "B22F18" : "B22F18", 
    "B22F19" : "B22F19", 
    "B22F20" : "B22F20", 
    "B22F21" : "B22F21", 
    "B22F22" : "B22F22", 
    "B22F23" : "B22F23", 
    "B22F24" : "B22F24", 
    "B22F25" : "B22F25", 
    "B23F1" : "B23F1", 
    "B23F2" : "B23F2", 
    "B23F3" : "B23F3", 
    "B23F4" : "B23F4", 
    "B23F5" : "B23F5", 
    "B23F6" : "B23F6", 
    "B23F7" : "B23F7", 
    "B23F8" : "B23F8", 
    "B23F9" : "B23F9", 
    "B23F10" : "B23F10", 
    "B23F11" : "B23F11", 
    "B23F12" : "B23F12", 
    "B23F13" : "B23F13", 
    "B23F14" : "B23F14", 
    "B23F16" : "B23F16", 
    "B23F17" : "B23F17", 
    "B23F18" : "B23F18", 
    "B23F19" : "B23F19", 
    "B23F20" : "B23F20", 
    "B23F21" : "B23F21", 
    "B23F22" : "B23F22", 
    "B23F23" : "B23F23", 
    "B23F24" : "B23F24", 
    "B23F25" : "B23F25", 
    "B23F26" : "B23F26", 
    "B23F27" : "B23F27", 
    "B23F28" : "B23F28", 
    "B23F29" : "B23F29", 
    "B23F30" : "B23F30", 
    "B23F31" : "B23F31", 
    "B23F32" : "B23F32", 
    "B24F1" : "B24F1", 
    "B24F2" : "B24F2", 
    "B24F3" : "B24F3", 
    "B24F4" : "B24F4", 
    "B24F5" : "B24F5", 
    "B24F6" : "B24F6", 
    "B24F7" : "B24F7", 
    "B24F8" : "B24F8", 
    "B24F9" : "B24F9", 
    "B24F10" : "B24F10", 
    "B25F1" : "B25F1", 
    "B25F2" : "B25F2", 
    "B25F3" : "B25F3", 
    "B25F4" : "B25F4", 
    "B25F5" : "B25F5", 
    "B25F6" : "B25F6", 
    "B25F7" : "B25F7", 
    "B25F8" : "B25F8", 
    "B25F9" : "B25F9", 
    "B25F10" : "B25F10", 
    "B25F11" : "B25F11", 
    "B25F12" : "B25F12", 
    "B25F13" : "B25F13", 
    "B25F14" : "B25F14", 
    "B25F15" : "B25F15", 
    "B25F16" : "B25F16", 
    "B26F1" : "B26F1", 
    "B26F2" : "B26F2", 
    "B26F3" : "B26F3", 
    "B26F4" : "B26F4", 
    "B26F5" : "B26F5", 
    "B26F6" : "B26F6", 
    "B26F7" : "B26F7", 
    "B26F8" : "B26F8", 
    "B26F9" : "B26F9", 
    "B27F1" : "B27F1", 
    "B27F2" : "B27F2", 
    "B27F3" : "B27F3", 
    "B27F4" : "B27F4", 
    "B27F5" : "B27F5", 
    "B27F6" : "B27F6", 
    "B27F7" : "B27F7", 
    "B27F8" : "B27F8", 
    "B28F1" : "B28F1", 
    "B28F2" : "B28F2", 
    "B28F3" : "B28F3", 
    "B28F4" : "B28F4", 
    "B28F5" : "B28F5", 
    "B28F6" : "B28F6", 
    "B28F7" : "B28F7", 
    "B28F8" : "B28F8", 
    "B29F1" : "B29F1", 
    "B29F2" : "B29F2", 
    "B29F3" : "B29F3", 
    "B29F4" : "B29F4", 
    "B29F5" : "B29F5", 
    "B29F6" : "B29F6", 
    "B29F7" : "B29F7", 
    "B29F8" : "B29F8", 
    "B29F9" : "B29F9", 
    "B29F10" : "B29F10", 
    "B30F1" : "B30F1", 
    "B30F2" : "B30F2", 
    "B30F3" : "B30F3", 
    "B30F4" : "B30F4", 
    "B30F5" : "B30F5", 
    "B30F6" : "B30F6", 
    "B30F7" : "B30F7", 
    "B30F8" : "B30F8", 
    "B30F9" : "B30F9", 
    "B30F10" : "B30F10", 
    "B30F11" : "B30F11", 
    "B30F12" : "B30F12", 
    "B30F13" : "B30F13", 
    "B30F14" : "B30F14", 
    "B30F15" : "B30F15", 
    "B31F1" : "B31F1", 
    "B31F2" : "B31F2", 
    "B31F3" : "B31F3", 
    "B31F4" : "B31F4", 
    "B31F5" : "B31F5", 
    "B31F6" : "B31F6", 
    "B31F7" : "B31F7", 
    "B31F8" : "B31F8", 
    "B31F9" : "B31F9", 
    "B31F10" : "B31F10", 
    "B31F11" : "B31F11", 
    "B31F12" : "B31F12", 
    "B31F13" : "B31F13", 
    "B31F14" : "B31F14", 
    "B31F15" : "B31F15", 
    "B32F1" : "B32F1", 
    "B32F2" : "B32F2", 
    "B32F3" : "B32F3", 
    "B32F4" : "B32F4", 
    "B32F5" : "B32F5", 
    "B32F6" : "B32F6", 
    "B32F7" : "B32F7", 
    "B32F8" : "B32F8", 
    "B32F9" : "B32F9", 
    "B32F10" : "B32F10", 
    "B32F11" : "B32F11", 
    "B32F12" : "B32F12", 
    "B32F13" : "B32F13", 
    "B33" : "B33", 
    "B34F1" : "B34F1", 
    "B34F2" : "B34F2", 
    "B34F3" : "B34F3", 
    "B34F4" : "B34F4", 
    "B34F5" : "B34F5", 
    "B34F6" : "B34F6", 
    "B34F7" : "B34F7", 
}

MATERIAL_TYPE_CHOICES = {
    "B": "Book or Book Manuscript",
    "A": "Article or Essay",
    "L": "Letter",
    "P": "Photo",
    "S": "Scrapbook",
    "V":"Video",
    "M":"Music",
    "X" : "Speech",
    "F" : "Fiction",
    "R" : "Book Review by Kermit",
    "Z" : "Reflections on Kermit",
}

SURVEY_STATUS_CHOICES = {
    "C": "Complete",
    "I" :"Interested",
    "P": "In-Progress",
    "N": "Not Surveyed",
}

EDGE_CHOICES = {
    "D" : "Directed",
    "U" : "Undirected",
    "M" : "Mutual",
}

RELATIONSHIP_TYPE_CHOICES = {
    "REF" : 'Reference',
    "RES" : 'Responding to',
    "AUT" : "Author",
    "REC" : "Recipient"
}

class Material(models.Model):
    title = models.CharField(max_length=200, blank = True, null = True)
    label = models.CharField(max_length=200, blank = True, null = True)
    first_line_of_text = models.CharField(max_length=200, blank=True, null = True)
    type_of_material = models.CharField(
        max_length=1,
        choices= MATERIAL_TYPE_CHOICES,
        blank=True
    )
    number_of_pages = models.IntegerField(blank=True, null= True)
    in_archive = models.BooleanField(default= False)
    archive_location = models.CharField(
        max_length=6,
        choices= ARCHIVE_LOCTAION_CHOICES,
        blank=True
    )
    survey_status = models.CharField(
        max_length=1,
        choices= SURVEY_STATUS_CHOICES,
        blank=True,
        default="N",
    )
    created_date = models.DateField(blank= True, null = True)
    summary = models.CharField(max_length=200, blank = True, null = True)
    image = models.URLField(blank=True, null = True)
    notes = models.CharField(max_length=600, blank = True, null = True)
    url_to_digital = models.URLField(blank=True, null = True)

    def __str__(self):
        return self.title

class M_to_Material(models.Model):
    base_material = models.ForeignKey(Material, on_delete=models.CASCADE)
    refrence_material = models.ForeignKey(Material, on_delete=models.CASCADE, related_name='ref_material')
    implied = models.BooleanField(default=False)
    implied_notes = models.CharField(max_length=200, blank = True, null = True)

    ref_label = models.CharField(max_length=50, blank = True, null = True)
    edge_type = models.CharField(
        max_length=1,
        choices= EDGE_CHOICES,
        default="D"
    )
    relationship_type = models.CharField(
        max_length=3,
        choices= RELATIONSHIP_TYPE_CHOICES,
        default="REF"
    )
    ref_notes = models.CharField(max_length=200, blank = True, null = True)
    ref_page =  models.IntegerField(blank=True, null = True)
    ref_paragraph =  models.IntegerField(blank=True, null = True)

class M_to_Person(models.Model):
    base_material = models.ForeignKey(Material, on_delete=models.CASCADE)
    refrence_person = models.ForeignKey(Person, on_delete=models.CASCADE)
    ref_count = models.IntegerField(default = 1)
    ref_label = models.CharField(max_length=50, blank = True, null = True)
    ref_notes = models.CharField(max_length=200, blank = True, null = True)
    edge_type = models.CharField(
        max_length=1,
        choices= EDGE_CHOICES,
        default="D"
    )
    relationship_type = models.CharField(
        max_length=3,
        choices= RELATIONSHIP_TYPE_CHOICES,
        default="REF"
    )

    implied = models.BooleanField(default=False)
    implied_notes = models.CharField(max_length=200, blank = True, null = True)
    ref_page =  models.IntegerField(blank=True, null = True)
    ref_paragraph =  models.IntegerField(blank=True, null = True)

class M_to_Organization(models.Model):
    base_material = models.ForeignKey(Material, on_delete=models.CASCADE)
    refrence_organization = models.ForeignKey(Organization, on_delete=models.CASCADE)
    ref_count = models.IntegerField(default = 1)
    ref_label = models.CharField(max_length=50, blank = True, null = True)
    edge_type = models.CharField(
        max_length=1,
        choices= EDGE_CHOICES,
        default="D"
    )

    relationship_type = models.CharField(
        max_length=3,
        choices= RELATIONSHIP_TYPE_CHOICES,
        default="REF"
    )

    ref_notes = models.CharField(max_length=200, blank = True, null = True)

    implied = models.BooleanField(default=False)
    implied_notes = models.CharField(max_length=200, blank = True, null = True)

    ref_page =  models.IntegerField(blank=True, null = True)
    ref_paragraph =  models.IntegerField(blank=True, null = True)

class M_to_Event(models.Model):
    base_material = models.ForeignKey(Material, on_delete=models.CASCADE)
    refrence_event = models.ForeignKey(Event, on_delete=models.CASCADE)
    ref_count = models.IntegerField(default = 1)
    ref_label = models.CharField(max_length=50, blank = True, null = True)
    edge_type = models.CharField(
        max_length=1,
        choices= EDGE_CHOICES,
        default="D"
    )
    relationship_type = models.CharField(
        max_length=3,
        choices= RELATIONSHIP_TYPE_CHOICES,
        default="REF"
    )
    ref_notes = models.CharField(max_length=200, blank = True, null = True)

    implied = models.BooleanField(default = False)
    implied_notes = models.CharField(max_length=200, blank = True, null = True)

    ref_page =  models.IntegerField(blank=True, null = True)
    ref_paragraph =  models.IntegerField(blank=True, null = True)

class M_to_Concept(models.Model):
    base_material = models.ForeignKey(Material, on_delete=models.CASCADE)
    refrence_concept = models.ForeignKey(Concept, on_delete=models.CASCADE)
    ref_count = models.IntegerField(default = 1)
    ref_label = models.CharField(max_length=50, blank = True, null = True)
    edge_type = models.CharField(
        max_length=1,
        choices= EDGE_CHOICES,
        default="D"
    )
    relationship_type = models.CharField(
        max_length=3,
        choices= RELATIONSHIP_TYPE_CHOICES,
        default="REF"
    )
    ref_notes = models.CharField(max_length=200, blank = True, null = True)

    implied = models.BooleanField(default=False)
    implied_notes = models.CharField(max_length=200, blank = True, null = True)

    ref_page =  models.IntegerField(blank=True, null = True)
    ref_paragraph =  models.IntegerField(blank=True, null = True)

class O_to_Organization(models.Model):
    base_org = models.ForeignKey(Organization, on_delete=models.CASCADE)
    to_org = models.ForeignKey(Organization, on_delete=models.CASCADE, related_name='ref_organization')
    affiliation_label = models.CharField(max_length=200, blank=True, null = True)
    affiliation_notes = models.CharField(max_length=200, blank = True, null = True)
    
    start_date = models.DateField(blank= True, null = True)
    end_date = models.DateField(blank= True, null = True)
    edge_type = models.CharField(
        max_length=1,
        choices= EDGE_CHOICES,
        default="D"
    )
    source = models.ManyToManyField(Material, symmetrical=False, blank=True, null = True)

    implied = models.BooleanField(default=False)
    implied_notes = models.CharField(max_length=200, blank = True, null = True)

class P_to_Organization(models.Model):
    base_person = models.ForeignKey(Person, on_delete=models.CASCADE)
    to_org = models.ForeignKey(Organization, on_delete=models.CASCADE)
    affiliation_label = models.CharField(max_length=200, blank = True, null = True)
    affiliation_notes = models.CharField(max_length=200, blank = True, null = True)
    
    start_date = models.DateField(blank = True, null = True)
    end_date = models.DateField(blank = True, null = True)
    edge_type = models.CharField(
        max_length=1,
        choices= EDGE_CHOICES,
        default="D"
    )
    source = models.ManyToManyField(Material, symmetrical=False, blank=True, null = True)

    implied = models.BooleanField(default=False)
    implied_notes = models.CharField(max_length=200, blank = True, null = True)

class P_to_Person(models.Model):
    base_person = models.ForeignKey(Person, on_delete=models.CASCADE)
    to_person = models.ForeignKey(Organization, on_delete=models.CASCADE)
    relationship_label = models.CharField(max_length=200, blank=True, null = True)
    relationship_notes = models.CharField(max_length=200, blank = True, null = True)
    
    start_date = models.DateField(blank = True, null = True)
    end_date = models.DateField(blank = True, null = True)
    edge_type = models.CharField(
        max_length=1,
        choices= EDGE_CHOICES,
        default="D"
    )
    source = models.ManyToManyField(Material, symmetrical=False, blank=True, null = True)

    implied = models.BooleanField(default=False)
    implied_notes = models.CharField(max_length=200, blank = True, null = True)

class P_to_Event(models.Model):
    base_person = models.ForeignKey(Person, on_delete=models.CASCADE)
    to_event = models.ForeignKey(Event, on_delete=models.CASCADE)
    relationship_label = models.CharField(max_length=200, blank = True, null = True)
    relationship_notes = models.CharField(max_length=200, blank = True, null = True)
    
    start_date = models.DateField(blank = True, null = True)
    end_date = models.DateField(blank = True, null = True)
    edge_type = models.CharField(
        max_length=1,
        choices= EDGE_CHOICES,
        default="D"
    )
    source = models.ManyToManyField(Material, symmetrical=False, blank=True, null = True)

    implied = models.BooleanField(default = False)
    implied_notes = models.CharField(max_length=200, blank = True, null = True)
