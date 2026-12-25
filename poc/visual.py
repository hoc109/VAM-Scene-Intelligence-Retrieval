"""Optional, local CLIP CPU search. No model or data downloads at runtime."""
import hashlib

import numpy as np

from .day01 import paths
from .ingest import read, require

MODEL = "Xenova/clip-vit-base-patch32"
REVISION = "6b7c523703ae26e39be4b03774966f8571c7f523"
DIGESTS = {
    "preprocessor_config.json": "6f638fb9401a6d6296feff533ee7efe657b787c49f954f82f5906b36ef2a1b1f",
    "tokenizer.json": "f7f3b7af117d467b58374797691a6438d3e6b9e9cef800dfd5dced7f697a90cd",
    "text_model_quantized.onnx": "73baab855d406190da9faa498cfedf65f15cf309f4cc7385b7b032e6d08e5c3a",
    "vision_model_quantized.onnx": "583fd1110a514667812fee7d684952aaf82a99b959760c8d7dca7e0ab9839299",
}


def cosine(query, images):
    q, x = np.asarray(query), np.asarray(images)
    require(q.ndim == 1 and x.ndim == 2 and x.shape[1] == q.size, "Incompatible embeddings")
    norms = np.linalg.norm(q) * np.linalg.norm(x, axis=1)
    require(np.all(np.isfinite(norms)) and np.all(norms > 0), "Invalid embedding norm")
    return (x @ q / norms).tolist()


def fuse(text, visual, c=60):
    """Equal scores share the same rank, so input order does not break ties."""
    require(len(text) == len(visual) and c >= 0, "Invalid rank inputs")
    scores = np.zeros(len(text))
    for values in (text, visual):
        require(np.all(np.isfinite(values)), "Invalid candidate score")
        ranks = {}
        for i, value in enumerate(sorted(values, reverse=True), 1):
            ranks.setdefault(value, i)
        scores += [1 / (c + ranks[value]) for value in values]
    return scores.tolist()


def clip_scores(folder, rows, query):
    from PIL import Image
    from onnxruntime import InferenceSession, SessionOptions
    from tokenizers import Tokenizer

    for name, expected in DIGESTS.items():
        digest = hashlib.sha256()
        with (folder / name).open("rb") as stream:
            for chunk in iter(lambda: stream.read(1048576), b""):
                digest.update(chunk)
        require(digest.hexdigest() == expected, f"Unexpected CLIP revision for {name}")
    cfg = read(folder / "preprocessor_config.json")
    size = cfg["size"]["shortest_edge"]
    mean = np.array(cfg["image_mean"], dtype=np.float32)
    std = np.array(cfg["image_std"], dtype=np.float32)

    def pixels(path):
        with Image.open(path) as image:
            width, height = image.size
            scale = size / min(width, height)
            w, h = int(width * scale), int(height * scale)
            rgb = image.convert("RGB").resize((w, h), Image.Resampling.BICUBIC)
            left, top = (w - size) // 2, (h - size) // 2
            crop = rgb.crop((left, top, left + size, top + size))
            array = np.asarray(crop, dtype=np.float32) * cfg["rescale_factor"]
            return ((array - mean) / std).transpose(2, 0, 1)

    options = SessionOptions()
    options.intra_op_num_threads = 2

    def session(kind):
        return InferenceSession(str(folder / f"{kind}_model_quantized.onnx"), options,
                                providers=["CPUExecutionProvider"])

    tokens = Tokenizer.from_file(str(folder / "tokenizer.json")).encode(query).ids
    require(len(tokens) <= 77, "Query exceeds CLIP context")
    text = session("text").run(["text_embeds"], {"input_ids": np.array([tokens], dtype=np.int64)})[0][0]
    encoder = session("vision")
    scores = []
    for row in rows:
        batch = np.stack([pixels(path) for path in paths(row)])
        images = encoder.run(["image_embeds"], {"pixel_values": batch})[0]
        scores.append(max(cosine(text, images)))
    return scores
