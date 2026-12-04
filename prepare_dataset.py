from pathlib import Path
import random
import shutil

images_dir = Path("Images")
labels_dir = Path("labels")
output_dir = Path("dataset")

random.seed(42)

images = [
    p for p in images_dir.iterdir()
    if p.suffix.lower() in [".jpg", ".jpeg", ".png", ".webp"]
]

random.shuffle(images)

train_end = int(len(images) * 0.7)
val_end = int(len(images) * 0.9)

splits = {
    "train": images[:train_end],
    "val": images[train_end:val_end],
    "test": images[val_end:]
}

for split, split_images in splits.items():

    image_output = output_dir / split / "images"
    label_output = output_dir / split / "labels"

    image_output.mkdir(parents=True, exist_ok=True)
    label_output.mkdir(parents=True, exist_ok=True)

    for image in split_images:

        label = labels_dir / f"{image.stem}.txt"

        shutil.copy2(image, image_output / image.name)

        with open(label, "r") as f:
            lines = f.readlines()

        new_lines = []

        for line in lines:
            parts = line.strip().split()

            if len(parts) == 5:
                parts[0] = "0"
                new_lines.append(" ".join(parts) + "\n")

        with open(label_output / label.name, "w") as f:
            f.writelines(new_lines)

    print(f"{split}: {len(split_images)} images")

print("Dataset preparation completed.")