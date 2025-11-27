from django.db import models

# Create your models here.
class EmojiStory (models.Model):
    translation = models.CharField(max_length=255) #original text
    emoji_sequence = models.JSONField()
    author_nickname = models.CharField(max_length=50, default="Anonymous")
    likes = models.IntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f" {self.translation[:20]} -> {' '.join(self.emoji_sequence)}"

class translation (models.Model):
    story = models.ForeignKey(EmojiStory, on_delete=models.CASCADE, related_name="translations")
    translation = models.CharField(max_length=255)
    votes = models.IntegerField(default=0)

    def __str__(self):
        return f"{self.story.id} : {self.translation[:20]} ({self.votes} votes)"

        