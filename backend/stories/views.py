from django.shortcuts import render

import json
from django.http import JsonResponse, HttpResponseNotAllowed
from django.views.decorators.csrf import csrf_exempt
from django.utils.dateformat import format as date_format

from .models import EmojiStory
from .utils import generate_emoji_story

def serialize_story(story: EmojiStory):
    return {
          "id": story.id,
            "emoji_sequence": story.emoji_sequence,
            "translation": story.translation,
            "author_nickname": story.author_nickname,
            "likes": story.likes,
            "created_at": date_format(story.created_at, "Y-m-d H:i:s"),
            
    }

@csrf_exempt
def story_create(request):
  if request.method == "POST":
      try:
          body = json.loads(request.body.decode("utf-8"))
          except json JSONDecodeError:
            return JsonResponse ({"error": "Invalid JSON"}, status=400)

            translation = body.get("translation", "").strip()
            author_nickname = body.get("author_nickname", "Anonymous").strip() or "Anonymous"
            emoji_sequence = body.get("emoji_sequence")

            if not translation:
              return JsonResponse({"error": "Translation is required"}, status=400)

              emoji_sequence = generate_emoji_story(translation)

              story = EmojiStory.objects.create(
                  translation=translation,
                  emoji_sequence=emoji_sequence,
                  author_nickname=author_nickname
              )

              return JsonResponse(serialize_story(story), status=201)

              return HttpResponseNotAllowed(["POST"])

def story_list(request):
    if request.method == "GET":
        stories = EmojiStory.objects.all().order_by("-created_at")
        serialized_stories = [serialize_story(story) for story in stories]
        return JsonResponse(serialized_stories, safe=False)
    else:
        return HttpResponseNotAllowed(["GET"])

                 