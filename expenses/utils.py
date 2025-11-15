CATEGORY_KEYWORDS = {
    'Food': ['pizza', 'burger', 'restaurant', 'coffee', 'snack'],
    'Travel': ['uber', 'bus', 'train', 'flight', 'taxi'],
    'Shopping': ['amazon', 'mall', 'clothes', 'electronics', 'grocery'],
    'Bills': ['electricity', 'water', 'internet', 'mobile', 'rent'],
}

def predict_category(description):
    desc = description.lower()
    for category, keywords in CATEGORY_KEYWORDS.items():
        if any(word in desc for word in keywords):
            return category
    return 'Other'
