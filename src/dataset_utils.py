# src/dataset_utils.py

# import os
# import random
# import shutil

# def split_data(src_dir, train_ratio=0.7, val_ratio=0.15, test_ratio=0.15, seed=42):
#     """
#     Split images into train / val / test folders.
#     Folder structure before split:
#     src_dir/
#         tree/
#         not_tree/
#     After split:
#     src_dir/
#         train/tree, train/not_tree
#         val/tree, val/not_tree
#         test/tree, test/not_tree
#     """
#     random.seed(seed)
#     classes = [cls for cls in os.listdir(src_dir) if os.path.isdir(os.path.join(src_dir, cls))]
    
#     for cls in classes:
#         cls_path = os.path.join(src_dir, cls)
#         images = [f for f in os.listdir(cls_path) if f.lower().endswith(('jpg', 'jpeg', 'png'))]
#         random.shuffle(images)
#         n = len(images)
#         train_end = int(n * train_ratio)
#         val_end = train_end + int(n * val_ratio)

#         for i, img in enumerate(images):
#             if i < train_end:
#                 folder = 'train'
#             elif i < val_end:
#                 folder = 'val'
#             else:
#                 folder = 'test'
            
#             dest_dir = os.path.join(src_dir, folder, cls)
#             os.makedirs(dest_dir, exist_ok=True)
#             shutil.move(os.path.join(cls_path, img), os.path.join(dest_dir, img))

#     print("Dataset split complete!")


import os
import random
import shutil

def split_data(src_dir, train_ratio=0.7, val_ratio=0.15, test_ratio=0.15, seed=42):
    random.seed(seed)
    classes = [cls for cls in os.listdir(src_dir) if os.path.isdir(os.path.join(src_dir, cls))]
    
    for cls in classes:
        cls_path = os.path.join(src_dir, cls)
        images = [f for f in os.listdir(cls_path) if f.lower().endswith(('jpg', 'jpeg', 'png'))]
        random.shuffle(images)
        n = len(images)
        train_end = int(n * train_ratio)
        val_end = train_end + int(n * val_ratio)

        print(f"Class '{cls}': {n} images → train {train_end}, val {val_end - train_end}, test {n - val_end}")

        for i, img in enumerate(images):
            if i < train_end:
                folder = 'train'
            elif i < val_end:
                folder = 'val'
            else:
                folder = 'test'
            
            dest_dir = os.path.join(src_dir, folder, cls)
            os.makedirs(dest_dir, exist_ok=True)
            shutil.move(os.path.join(cls_path, img), os.path.join(dest_dir, img))

    print("\n✅ Dataset split complete!")

# ✅ Add this to actually run it when executed directly
if __name__ == "__main__":
    split_data("data/classifier")
