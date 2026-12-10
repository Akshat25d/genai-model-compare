from chains import run_model
import time

def compare_models(question, level):
    results = []
    for key, settings in MODELS.items():
        start = time.time()
        try:
            # TODO 1: call run_model
            data = run_model(key, question, level)
            # TODO 2: append a dict with: label, ok=True, data, seconds
            results.append({
                "label": settings["label"],  # e.g. "Mistral"
                "ok": True,  # it worked
                "data": data,  # the model's answer
                "seconds": round(time.time() - start, 1),  # now minus start
            })
        except Exception as error:
            # TODO 3: append a dict with: label, ok=False, error, seconds
            results.append({
                "label": settings["label"],
                "ok": False,
                "error": str(error),
                "seconds": round(time.time() - start, 1),
            })
    return results