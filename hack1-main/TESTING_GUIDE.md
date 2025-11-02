# 🧪 Testing Guide - Best Diseases to Verify

## ✅ BEST DISEASES TO TEST (Highest Accuracy Expected)

### Top Tier (2000+ images - Highest Accuracy)
1. **Tomato septoria leaf spot** - 2,194 images ⭐ BEST
2. **Cassava bacterial blight** - 2,091 images ⭐ BEST

### High Tier (1000-2000 images - Very Good Accuracy)
3. **Cashew anthracnose** - 1,383 images ✅ EXCELLENT
4. **Cashew red rust** - 1,345 images ✅ EXCELLENT
5. **Tomato leaf blight** - 1,040 images ✅ EXCELLENT
6. **Maize leaf spot** - 1,007 images ✅ EXCELLENT
7. **Cashew leaf miner** - 1,102 images ✅ EXCELLENT
8. **Cashew healthy** - 1,094 images ✅ EXCELLENT
9. **Cassava brown spot** - 1,184 images ✅ EXCELLENT

### Good Tier (500-1000 images - Good Accuracy)
10. **Cassava healthy** - 954 images ✅ GOOD
11. **Cassava mosaic** - 964 images ✅ GOOD
12. **Maize leaf blight** - 804 images ✅ GOOD
13. **Maize streak virus** - 783 images ✅ GOOD
14. **Maize leaf beetle** - 758 images ✅ GOOD
15. **Tomato verticulium wilt** - 618 images ✅ GOOD
16. **Cassava green mite** - 812 images ✅ GOOD

### Lower Tier (Less than 500 images - May have lower accuracy)
17. **Maize grasshoper** - 538 images ⚠️ OK
18. **Tomato leaf curl** - 414 images ⚠️ OK
19. **Cashew gumosis** - 313 images ⚠️ OK
20. **Tomato healthy** - 376 images ⚠️ OK
21. **Maize fall armyworm** - 228 images ⚠️ LOW
22. **Maize healthy** - 166 images ⚠️ LOW

---

## 🎯 Recommended Test Images

### For BEST Results (Use these first):
1. **Tomato septoria leaf spot** - Highest confidence expected
2. **Cassava bacterial blight** - Very reliable predictions
3. **Cashew anthracnose** - Excellent accuracy
4. **Cashew red rust** - High confidence
5. **Tomato leaf blight** - Good results

### For Quick Verification:
- Use images from the **validation** folder for testing
- Path: `dataset/validation/[disease_name]/`

### Testing Strategy:
1. **Start with high-image-count diseases** (2000+ images)
2. **Test medium-count diseases** (1000-2000 images)
3. **Verify low-count diseases** work (may have lower confidence)

---

## 📊 Expected Accuracy by Class

| Disease Class | Training Images | Expected Accuracy | Test Priority |
|--------------|----------------|-------------------|---------------|
| Tomato septoria leaf spot | 2,194 | 90-95% | ⭐⭐⭐ HIGHEST |
| Cassava bacterial blight | 2,091 | 90-95% | ⭐⭐⭐ HIGHEST |
| Cashew anthracnose | 1,383 | 85-90% | ⭐⭐ HIGH |
| Cashew red rust | 1,345 | 85-90% | ⭐⭐ HIGH |
| Tomato leaf blight | 1,040 | 85-90% | ⭐⭐ HIGH |
| Maize leaf spot | 1,007 | 85-90% | ⭐⭐ HIGH |
| Others (1000+) | 1000-1100 | 80-85% | ⭐ HIGH |
| Medium (500-1000) | 500-999 | 75-80% | ✅ GOOD |
| Low (<500) | <500 | 60-75% | ⚠️ VARIABLE |

---

## 🖼️ Where to Find Test Images

### Option 1: Use Validation Set (Recommended)
```
dataset/validation/
  ├── Tomato septoria leaf spot/
  │   └── [test images here]
  ├── Cassava bacterial blight/
  │   └── [test images here]
  └── ... (other classes)
```

### Option 2: Use Your Own Images
- Upload any crop leaf image
- The model will predict from all 22 classes
- Best results with clear, well-lit images of leaves

---

## ✅ Verification Checklist

- [ ] Test with Tomato septoria leaf spot (highest accuracy)
- [ ] Test with Cassava bacterial blight (very reliable)
- [ ] Test with a healthy plant (Cashew/Cassava/Maize/Tomato)
- [ ] Test with various disease types
- [ ] Verify confidence scores are reasonable (>50% for top prediction)
- [ ] Check that top 3 predictions make sense

---

## 💡 Tips for Best Results

1. **Use clear images** - Good lighting, focused leaves
2. **Single leaf or few leaves** - Better than entire plant photos
3. **Well-lit images** - Natural or bright lighting works best
4. **Test multiple images** - Don't rely on single prediction
5. **Check confidence scores** - Higher confidence = more reliable

---

## 🎯 Quick Test Recommendation

**Start with these 5 for best verification:**
1. Tomato septoria leaf spot (2,194 images)
2. Cassava bacterial blight (2,091 images)
3. Cashew anthracnose (1,383 images)
4. Cashew red rust (1,345 images)
5. Tomato leaf blight (1,040 images)

These have the most training data and should give the most accurate predictions!

