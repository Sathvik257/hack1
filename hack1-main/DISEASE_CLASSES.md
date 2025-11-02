# 🌾 22 Disease Classes - Complete Reference

## Complete List of Disease Classes Supported

### Cashew Diseases (5 classes)
1. **Cashew anthracnose** - Fungal disease causing leaf spots and fruit rot
2. **Cashew gumosis** - Gum exudation disease affecting trunk and branches
3. **Cashew healthy** - Healthy cashew plants (no disease)
4. **Cashew leaf miner** - Pest damage from leaf mining insects
5. **Cashew red rust** - Rust disease causing reddish-brown spots

### Cassava Diseases (5 classes)
6. **Cassava bacterial blight** - Bacterial infection causing leaf blight
7. **Cassava brown spot** - Fungal disease with brown leaf spots
8. **Cassava green mite** - Mite infestation causing leaf damage
9. **Cassava healthy** - Healthy cassava plants (no disease)
10. **Cassava mosaic** - Viral disease causing mosaic patterns on leaves

### Maize Diseases (7 classes)
11. **Maize fall armyworm** - Pest damage from fall armyworm caterpillars
12. **Maize grasshoper** - Damage from grasshopper feeding
13. **Maize healthy** - Healthy maize plants (no disease)
14. **Maize leaf beetle** - Beetle damage on maize leaves
15. **Maize leaf blight** - Fungal blight disease
16. **Maize leaf spot** - Fungal spot disease
17. **Maize streak virus** - Viral disease causing streak patterns

### Tomato Diseases (5 classes)
18. **Tomato healthy** - Healthy tomato plants (no disease)
19. **Tomato leaf blight** - Fungal blight affecting tomato leaves
20. **Tomato leaf curl** - Viral disease causing leaf curling
21. **Tomato septoria leaf spot** - Fungal disease with distinct leaf spots
22. **Tomato verticulium wilt** - Fungal wilt disease affecting the plant

---

## Dataset Statistics

- **Total Classes**: 22
- **Total Training Images**: ~20,168
- **Total Validation Images**: ~5,052
- **Disease Categories**: 
  - 4 plant types (Cashew, Cassava, Maize, Tomato)
  - 17 disease types
  - 5 healthy plant classes

---

## Model Information

The AI model is trained to detect and classify these 22 classes with high accuracy using:
- **Base Model**: MobileNetV2 (pre-trained on ImageNet)
- **Transfer Learning**: Fine-tuned for crop disease classification
- **Input Size**: 224x224 pixels
- **Output**: 22-class softmax predictions with confidence scores

---

## Usage

Once the model training is complete, you can:
1. Upload any crop leaf image
2. Get top 3 predictions with confidence scores
3. Identify the disease or confirm plant health

---

**Note**: The model shows the top 3 most likely diseases/conditions, helping with accurate diagnosis even if the primary prediction has lower confidence.

