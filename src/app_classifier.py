import streamlit as st
import torch
from torchvision import models, transforms
from PIL import Image
import torch.nn.functional as F

# -------------------- CONFIG --------------------
MODEL_PATH = 'models/classifier/mobilenetv2_best.pt'
DEVICE = 'cuda' if torch.cuda.is_available() else 'cpu'
IMG_SIZE = 224
THRESHOLD = 0.8  # Confidence threshold

# -------------------- LOAD MODEL --------------------
@st.cache_resource
def load_model():
    model = models.mobilenet_v2(weights=None)
    model.classifier[1] = torch.nn.Linear(model.last_channel, 2)
    model.load_state_dict(torch.load(MODEL_PATH, map_location=DEVICE))
    model.to(DEVICE).eval()
    return model

model = load_model()

# -------------------- TRANSFORMS --------------------
transform = transforms.Compose([
    transforms.Resize(256),
    transforms.CenterCrop(IMG_SIZE),
    transforms.ToTensor(),
    transforms.Normalize([0.485, 0.456, 0.406],
                         [0.229, 0.224, 0.225])
])

# -------------------- PREDICTION FUNCTION --------------------
def predict_image(image):
    img = image.convert('RGB')
    x = transform(img).unsqueeze(0).to(DEVICE)
    with torch.no_grad():
        logits = model(x)
        probs = F.softmax(logits, dim=1)
        prob_tree = probs[0, 1].item()
    label = 'tree' if prob_tree >= THRESHOLD else 'not_tree'
    return label, prob_tree

# -------------------- STREAMLIT UI --------------------
st.set_page_config(page_title="Tree Classifier 🌳", page_icon="🌳")

st.title("🌳 Tree Classification App")
st.write("Upload an image, and the model will tell whether it’s a **tree** or **not**.")

uploaded_file = st.file_uploader("Upload an image...", type=["jpg", "jpeg", "png"])

if uploaded_file is not None:
    image = Image.open(uploaded_file)
    st.image(image, caption="Uploaded Image", use_column_width=True)

    with st.spinner("Analyzing image..."):
        label, prob = predict_image(image)

    st.write("---")
    if label == "tree":
        st.success(f"✅ Yes, this is a **tree**! (Confidence: {prob:.3f})")
        st.info("Proceed with further tree-related analysis 🌿")
    else:
        st.error(f"🚫 This is **not a tree**. Please upload a tree image.")
        st.info(f"Confidence (tree): {prob:.3f}")
