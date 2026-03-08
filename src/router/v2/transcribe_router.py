from fastapi import APIRouter, UploadFile

from depends import lock, model

transcribe_router = APIRouter(prefix="/transcribe", tags=["transcribe"])


@transcribe_router.post("")
async def transcribe(audio: UploadFile) -> dict:
    async with lock:
        segments, info = model.transcribe(audio=audio.file, word_timestamps=True)        
        results = []
        for segment in segments:
            for word in segment.words:
                results.append({
                    "word": word.word,
                    "start": word.start,
                    "end": word.end,
                    "probability": word.probability
                })
        return {"language": info.language, "words": results}