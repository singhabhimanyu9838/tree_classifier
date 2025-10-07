# src/inference_classifier.py

# import torch
# from torchvision import transforms, models
# from PIL import Image
# import torch.nn.functional as F

# # -------------------- CONFIG --------------------
# MODEL_PATH = 'models/classifier/mobilenetv2_best.pt'
# DEVICE = 'cuda' if torch.cuda.is_available() else 'cpu'
# IMG_SIZE = 224
# THRESHOLD = 0.8  # Confidence threshold for classifying as tree

# # -------------------- TRANSFORMS --------------------
# transform = transforms.Compose([
#     transforms.Resize(256),
#     transforms.CenterCrop(IMG_SIZE),
#     transforms.ToTensor(),
#     transforms.Normalize([0.485, 0.456, 0.406],
#                          [0.229, 0.224, 0.225])
# ])

# # -------------------- LOAD MODEL --------------------
# model = models.mobilenet_v2(pretrained=False)
# model.classifier[1] = torch.nn.Linear(model.last_channel, 2)
# model.load_state_dict(torch.load(MODEL_PATH, map_location=DEVICE))
# model.to(DEVICE).eval()

# # -------------------- PREDICTION FUNCTION --------------------
# def predict(image_path):
#     img = Image.open(image_path).convert('RGB')
#     x = transform(img).unsqueeze(0).to(DEVICE)
#     with torch.no_grad():
#         logits = model(x)
#         probs = F.softmax(logits, dim=1)
#         prob_tree = probs[0, 1].item()
#     label = 'tree' if prob_tree >= THRESHOLD else 'not_tree'
#     return label, prob_tree

# # -------------------- CLI USAGE --------------------
# if __name__ == '__main__':
#     import sys
#     if len(sys.argv) < 2:
#         print("Usage: python inference_classifier.py <image_path>")
#         sys.exit(1)
#     image_path = sys.argv[1]
#     label, prob = predict(image_path)
#     print(f"Prediction: {label} | Confidence: {prob:.3f}")





# import os
# import sys
# import torch
# import torch.nn.functional as F
# from torchvision import transforms, models
# from PIL import Image

# # -------------------- CONFIG --------------------
# MODEL_PATH = 'models/classifier/mobilenetv2_best.pt'
# DEVICE = 'cuda' if torch.cuda.is_available() else 'cpu'
# IMG_SIZE = 224
# THRESHOLD = 0.8  # Confidence threshold for "tree"
# CLASS_NAMES = ['not_tree', 'tree']

# # -------------------- TRANSFORMS --------------------
# transform = transforms.Compose([
#     transforms.Resize(256),
#     transforms.CenterCrop(IMG_SIZE),
#     transforms.ToTensor(),
#     transforms.Normalize([0.485, 0.456, 0.406],
#                          [0.229, 0.224, 0.225])
# ])

# # -------------------- LOAD MODEL --------------------
# model = models.mobilenet_v2(pretrained=False)
# model.classifier[1] = torch.nn.Linear(model.last_channel, 2)
# model.load_state_dict(torch.load(MODEL_PATH, map_location=DEVICE))
# model.to(DEVICE).eval()

# # -------------------- PREDICTION FUNCTION --------------------
# def predict(image_path):
#     if not os.path.exists(image_path):
#         raise FileNotFoundError(f"❌ Image not found: {image_path}")
    
#     img = Image.open(image_path).convert('RGB')
#     x = transform(img).unsqueeze(0).to(DEVICE)

#     with torch.no_grad():
#         logits = model(x)
#         probs = F.softmax(logits, dim=1).cpu().numpy()[0]

#     prob_tree = probs[1]
#     label = 'tree' if prob_tree >= THRESHOLD else 'not_tree'

#     print(f"🖼️ Image: {image_path}")
#     print(f"🌳 Prediction: {label}")
#     print(f"   ➤ Tree Confidence: {probs[1]:.3f}")
#     print(f"   ➤ Not-tree Confidence: {probs[0]:.3f}")

#     return label, prob_tree

# # -------------------- CLI USAGE --------------------
# if __name__ == '__main__':
#     if len(sys.argv) < 2:
#         print("Usage: python inference_classifier.py <image_path>")
#         sys.exit(1)

#     image_path = sys.argv[1]
#     predict(image_path)




import torch
from torchvision import transforms, models
from PIL import Image
import torch.nn.functional as F
import sys

# -------------------- CONFIG --------------------
MODEL_PATH = 'models/classifier/mobilenetv2_best.pt'
DEVICE = 'cuda' if torch.cuda.is_available() else 'cpu'
IMG_SIZE = 224
THRESHOLD = 0.8  # Confidence threshold for classifying as tree

# -------------------- TRANSFORMS --------------------
transform = transforms.Compose([
    transforms.Resize(256),
    transforms.CenterCrop(IMG_SIZE),
    transforms.ToTensor(),
    transforms.Normalize([0.485, 0.456, 0.406],
                         [0.229, 0.224, 0.225])
])

# -------------------- LOAD MODEL --------------------
# use weights=None instead of deprecated pretrained=False
model = models.mobilenet_v2(weights=None)
model.classifier[1] = torch.nn.Linear(model.last_channel, 2)
model.load_state_dict(torch.load(MODEL_PATH, map_location=DEVICE))
model.to(DEVICE).eval()

# -------------------- PREDICTION FUNCTION --------------------
def predict(image_path):
    img = Image.open(image_path).convert('RGB')
    x = transform(img).unsqueeze(0).to(DEVICE)
    with torch.no_grad():
        logits = model(x)
        probs = F.softmax(logits, dim=1)
        prob_tree = probs[0, 1].item()
    label = 'tree' if prob_tree >= THRESHOLD else 'not_tree'
    return label, prob_tree

# -------------------- CLI USAGE --------------------
if __name__ == '__main__':
    if len(sys.argv) < 2:
        print("Usage: python inference_classifier.py <image_path>")
        sys.exit(1)
    image_path = sys.argv[1]
    label, prob = predict(image_path)
    print(f"Prediction: {label} | Confidence: {prob:.3f}")
