from pathlib import Path

from PIL import Image, ImageDraw, ImageFont


ROOT = Path(__file__).resolve().parent
ASSETS = ROOT / "deck_assets"
PREVIEWS = ROOT / "deck_previews"
PREVIEWS.mkdir(exist_ok=True)

W, H = 1600, 900
NAVY = "#17324D"
BLUE = "#2563EB"
GREEN = "#16803C"
TEXT = "#1F2937"
MUTED = "#64748B"
BG = "#F8FAFC"
LINE = "#D7DEE8"
LIGHT_BLUE = "#EAF2FF"
PALE_GREEN = "#EAF8EF"


def font(size, bold=False):
    candidates = [
        "C:/Windows/Fonts/aptos-bold.ttf" if bold else "C:/Windows/Fonts/aptos.ttf",
        "C:/Windows/Fonts/segoeuib.ttf" if bold else "C:/Windows/Fonts/segoeui.ttf",
        "C:/Windows/Fonts/arialbd.ttf" if bold else "C:/Windows/Fonts/arial.ttf",
    ]
    for candidate in candidates:
        if Path(candidate).exists():
            return ImageFont.truetype(candidate, size)
    return ImageFont.load_default()


F_TITLE = font(44, True)
F_HERO = font(68, True)
F_BODY = font(26)
F_BODY_B = font(26, True)
F_SMALL = font(18)
F_SMALL_B = font(18, True)
F_METRIC = font(54, True)


def new_slide():
    return Image.new("RGB", (W, H), BG)


def draw_title(draw, title, kicker=""):
    if kicker:
        draw.text((78, 43), kicker.upper(), fill=BLUE, font=F_SMALL_B)
    draw.text((78, 78), title, fill=NAVY, font=F_TITLE)
    draw.line((78, 158, 200, 158), fill=BLUE, width=5)


def footer(draw, n):
    draw.text((1470, 846), str(n).zfill(2), fill="#9AA7B5", font=F_SMALL)


def bullets(draw, items, xy, width=700, line_gap=43):
    x, y = xy
    for item in items:
        draw.ellipse((x, y + 9, x + 10, y + 19), fill=BLUE)
        draw.text((x + 28, y), item, fill=TEXT, font=F_BODY)
        y += line_gap


def card(draw, box, fill="#FFFFFF", outline=LINE):
    draw.rounded_rectangle(box, radius=16, fill=fill, outline=outline, width=2)


def metric(draw, xy, value, label, color=NAVY):
    x, y = xy
    draw.text((x, y), value, fill=color, font=F_METRIC)
    draw.text((x, y + 70), label.upper(), fill=MUTED, font=F_SMALL_B)


def paste_asset(img, asset_name, box):
    asset = Image.open(ASSETS / asset_name).convert("RGB")
    x1, y1, x2, y2 = box
    max_w, max_h = x2 - x1, y2 - y1
    asset.thumbnail((max_w, max_h), Image.Resampling.LANCZOS)
    x = x1 + (max_w - asset.width) // 2
    y = y1 + (max_h - asset.height) // 2
    img.paste(asset, (x, y))


def save(img, n):
    img.save(PREVIEWS / f"slide_{n:02d}.png", quality=95)


def slide_basic(n, title, kicker, left, right=None):
    img = new_slide()
    d = ImageDraw.Draw(img)
    draw_title(d, title, kicker)
    bullets(d, left, (105, 220))
    if right:
        card(d, (835, 205, 1450, 690))
        bullets(d, right, (880, 260), line_gap=40)
    footer(d, n)
    save(img, n)


# 1
img = new_slide()
d = ImageDraw.Draw(img)
d.rectangle((0, 0, 505, H), fill=NAVY)
d.line((104, 655, 416, 655), fill="#60A5FA", width=7)
d.text((585, 160), "Predicting\nResale Value\nof Cars", fill=NAVY, font=F_HERO, spacing=6)
d.text((590, 435), "Machine Learning project using the CarDekho dataset", fill=MUTED, font=F_BODY)
d.text((590, 650), "Name\nCourse / Institution", fill=TEXT, font=F_BODY_B, spacing=8)
d.text((106, 736), "Academic Evaluation Deck", fill="#D8E8FF", font=F_SMALL_B)
footer(d, 1)
save(img, 1)

slide_basic(2, "Problem Statement", "Project Context", [
    "Used-car prices vary by age, usage, fuel, brand, engine, and power.",
    "Manual valuation is inconsistent and often biased by seller expectations.",
    "The project predicts resale price from structured vehicle details.",
], [
    "Relevant to CarDekho, OLX, and Cars24.",
    "Helps buyers estimate fair prices.",
    "Helps sellers set realistic resale prices.",
    "Supports faster and more transparent decisions.",
])

slide_basic(3, "Objectives", "What the project set out to do", [
    "Handle missing values and detect outliers.",
    "Engineer useful predictors from raw vehicle attributes.",
    "Study feature relationships using correlation.",
    "Build regression models for price prediction.",
    "Evaluate accuracy using MAE, RMSE, and R².",
])

img = new_slide(); d = ImageDraw.Draw(img); draw_title(d, "Dataset Description", "CarDekho dataset")
metric(d, (110, 230), "15,411", "Records", BLUE)
metric(d, (430, 230), "14", "Columns before cleaning", NAVY)
metric(d, (770, 230), "selling_price", "Target variable", GREEN)
bullets(d, ["Numerical: age, km driven, mileage, engine, max power, seats.",
            "Categorical: brand, seller type, fuel type, transmission type.",
            "Target: resale value of the vehicle in Indian rupees."], (115, 445))
card(d, (900, 445, 1370, 650)); d.text((948, 515), "Vehicle specs + usage + seller details\ncombine to explain resale value.", fill=TEXT, font=F_BODY, spacing=8)
footer(d, 4); save(img, 4)

slide_basic(5, "Initial Plan", "What was planned", [
    "Data preprocessing",
    "Feature engineering",
    "Correlation-based feature selection",
    "Regression model training",
    "Flask web app deployment",
])

img = new_slide(); d = ImageDraw.Draw(img); draw_title(d, "Data Cleaning", "What was done")
bullets(d, ["No missing values were found.",
            "Numeric columns were converted to proper numeric types.",
            "IQR detected unusual selling-price records.",
            "Outliers were retained as valid premium-car observations."], (95, 215), line_gap=40)
metric(d, (105, 630), "1,386", "Selling-price outliers detected", GREEN)
paste_asset(img, "selling_price_outliers.png", (720, 200, 1110, 510))
paste_asset(img, "km_driven_outliers.png", (1115, 200, 1480, 510))
footer(d, 6); save(img, 6)

slide_basic(7, "Feature Engineering", "Final implementation", [
    "Renamed vehicle_age to age.",
    "Created power_to_engine = max_power / engine.",
    "Used one-hot encoding for categorical variables.",
    "Dropped Unnamed: 0, car_name, and model.",
    "Kept brand as a useful vehicle identity signal.",
])

img = new_slide(); d = ImageDraw.Draw(img); draw_title(d, "Feature Selection", "Correlation and multicollinearity")
paste_asset(img, "correlation_heatmap.png", (80, 190, 830, 790))
bullets(d, ["Heatmap highlighted numeric feature relationships.",
            "max_power, engine, and age showed strong price relevance.",
            "Highly related variables were reviewed for redundancy.",
            "Categorical fields were retained through one-hot encoding."], (900, 240), line_gap=42)
metric(d, (900, 640), "max_power", "Key predictor", BLUE)
footer(d, 8); save(img, 8)

slide_basic(9, "Model Building", "Baseline to final model", [
    "Linear Regression was used as a simple baseline.",
    "Random Forest was selected as the final model.",
    "Random Forest captures nonlinear feature interactions.",
    "It works well with mixed numerical and encoded categorical data.",
])

img = new_slide(); d = ImageDraw.Draw(img); draw_title(d, "Model Evaluation", "Random Forest performance")
metric(d, (110, 230), "₹1.02 lakh", "Mean Absolute Error", BLUE)
metric(d, (570, 230), "₹2.26 lakh", "Root Mean Squared Error", NAVY)
metric(d, (1080, 230), "0.932", "R² Score", GREEN)
d.line((110, 390, 1390, 390), fill=LINE, width=3)
bullets(d, ["The final model explains about 93% of test-set price variation.",
            "Average prediction error is close to one lakh rupees.",
            "RMSE is higher because expensive-car errors are penalized more.",
            "Random Forest substantially improves over Linear Regression."], (125, 480), line_gap=45)
footer(d, 10); save(img, 10)

img = new_slide(); d = ImageDraw.Draw(img); draw_title(d, "Visualization of Results", "How predictions behave")
paste_asset(img, "residual_distribution.png", (95, 210, 725, 700))
paste_asset(img, "actual_vs_predicted.png", (840, 210, 1450, 700))
d.text((165, 735), "Residuals cluster near zero; predictions generally track actual resale prices.", fill=MUTED, font=F_BODY)
footer(d, 11); save(img, 11)

slide_basic(12, "Insights", "What the model reveals", [
    "Model performs strongly for common low-to-mid range vehicles.",
    "Prediction error increases for expensive cars with fewer comparable samples.",
    "Power and engine capacity are major drivers of resale price.",
    "Older vehicles generally show lower expected resale value.",
    "Dataset imbalance explains less stable premium-car predictions.",
])

img = new_slide(); d = ImageDraw.Draw(img); draw_title(d, "Sample Predictions", "Actual vs predicted values")
rows = [("1", "₹12,80,000", "₹12,38,600"), ("2", "₹30,00,000", "₹30,29,450"), ("3", "₹2,70,000", "₹2,76,415"), ("4", "₹2,65,000", "₹2,65,840"), ("5", "₹3,50,000", "₹3,60,093")]
x, y = 145, 225; widths = [160, 450, 450]
d.rounded_rectangle((x, y, x + sum(widths), y + 58), radius=12, fill=NAVY)
for i, h in enumerate(["Sample", "Actual price", "Predicted price"]):
    d.text((x + sum(widths[:i]) + 25, y + 17), h, fill="white", font=F_SMALL_B)
for r, row in enumerate(rows):
    yy = y + 76 + r * 66
    d.rectangle((x, yy, x + sum(widths), yy + 52), fill="#FFFFFF" if r % 2 == 0 else "#F1F5F9", outline="#E2E8F0")
    for i, val in enumerate(row):
        d.text((x + sum(widths[:i]) + 25, yy + 15), val, fill=GREEN if i == 2 else TEXT, font=F_BODY_B if i == 2 else F_BODY)
footer(d, 13); save(img, 13)

slide_basic(14, "Deployment Plan", "From model file to prediction", [
    "Save trained model and feature columns as pickle files.",
    "Load model and transform user form inputs in Flask.",
    "Match columns and one-hot categories safely.",
    "Return resale price in rupee format.",
])

img = new_slide(); d = ImageDraw.Draw(img); draw_title(d, "Expected Output", "Web app flow")
card(d, (115, 205, 660, 705)); d.text((160, 255), "User inputs", fill=NAVY, font=F_TITLE)
bullets(d, ["Age, KM driven, mileage", "Engine, max power, seats", "Brand, fuel, seller, transmission"], (170, 355), line_gap=45)
d.line((720, 455, 850, 455), fill=BLUE, width=6)
card(d, (895, 205, 1425, 705), PALE_GREEN); d.text((960, 255), "Predicted price", fill=GREEN, font=F_TITLE)
d.text((1030, 390), "₹5,50,000", fill=NAVY, font=F_METRIC)
d.text((970, 500), "Displayed clearly after model prediction.", fill=MUTED, font=F_BODY)
footer(d, 15); save(img, 15)

slide_basic(16, "Conclusion", "Project outcome", [
    "Random Forest achieved strong predictive performance.",
    "Feature engineering improved vehicle representation.",
    "The project has practical value for resale estimation.",
    "Saved model files make a Flask interface possible.",
], ["Final R² Score: 0.932", "Average Error: ₹1.02 lakh"])

slide_basic(17, "Future Work", "Next improvements", [
    "Add newer listings and wider market coverage.",
    "Include ownership history, location, and service records.",
    "Explore vehicle image-based condition scoring.",
    "Host the Flask app online for public access.",
])

thumbs = []
for p in sorted(PREVIEWS.glob("slide_*.png")):
    im = Image.open(p).resize((320, 180), Image.Resampling.LANCZOS)
    thumbs.append((p.name, im))

montage = Image.new("RGB", (4 * 360, 5 * 230), "white")
draw = ImageDraw.Draw(montage)
for idx, (name, im) in enumerate(thumbs):
    col, row = idx % 4, idx // 4
    x, y = col * 360 + 20, row * 230 + 20
    montage.paste(im, (x, y))
    draw.text((x, y + 188), name, fill=MUTED, font=F_SMALL)
montage.save(PREVIEWS / "montage.png", quality=95)

print(PREVIEWS)
