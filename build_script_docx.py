from pathlib import Path

from docx import Document
from docx.enum.section import WD_SECTION_START
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_CELL_VERTICAL_ALIGNMENT
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Inches, Pt, RGBColor


OUTPUT = Path("Car_Price_Prediction_Presentation_Script.docx")

NAVY = RGBColor(23, 50, 77)
BLUE = RGBColor(37, 99, 235)
GREEN = RGBColor(22, 128, 60)
TEXT = RGBColor(31, 41, 55)
MUTED = RGBColor(100, 116, 139)
LIGHT_BLUE = "EAF2FF"
PALE_GREEN = "EAF8EF"
LINE = "D7DEE8"


slides = [
    {
        "title": "Slide 1: Title Slide",
        "opening": "Good morning/afternoon. My project is titled “Predicting Resale Value of Cars.”",
        "key": [
            "In this project, I used machine learning to predict the selling price of used cars based on their specifications.",
        ],
        "emphasize": "The goal is to make resale price estimation more data-driven and less dependent on guesswork.",
        "transition": "I’ll start by explaining the problem and why it is useful in real life.",
    },
    {
        "title": "Slide 2: Problem Statement",
        "opening": "The main problem is that used-car pricing is not always straightforward.",
        "key": [
            "The resale value depends on many factors like age, kilometers driven, brand, fuel type, engine, and power.",
        ],
        "emphasize": "Platforms like CarDekho, OLX, and Cars24 need fair price estimation to help both buyers and sellers.",
        "transition": "To solve this, I defined a few clear objectives for the project.",
    },
    {
        "title": "Slide 3: Objectives",
        "opening": "These were the main objectives of my project.",
        "key": [
            "I wanted to clean the dataset, handle outliers, create useful features, select important variables, and build a regression model.",
        ],
        "emphasize": "Regression means predicting a continuous numerical value, in this case, the car price.",
        "transition": "Next, I’ll explain the dataset used for this project.",
    },
    {
        "title": "Slide 4: Dataset Description",
        "opening": "I used the CarDekho dataset for this project.",
        "key": [
            "The dataset contains around 15,411 records and includes both numerical and categorical features.",
            "Numerical features include age, kilometers driven, mileage, engine, max power, and seats.",
            "Categorical features include brand, fuel type, seller type, and transmission.",
        ],
        "emphasize": "The target variable is the selling price of the car.",
        "transition": "After understanding the dataset, I planned the complete ML workflow.",
    },
    {
        "title": "Slide 5: Initial Plan",
        "opening": "This slide shows the initial plan I followed for the project.",
        "key": [
            "The workflow started with preprocessing, then feature engineering, feature selection, model building, and deployment planning.",
        ],
        "emphasize": "The idea was not just to train a model, but also to make it usable through a Flask web application.",
        "transition": "Let’s now look at what was actually done during data cleaning.",
    },
    {
        "title": "Slide 6: Data Cleaning",
        "opening": "In the data cleaning step, I first checked for missing values.",
        "key": [
            "The dataset had no missing values, so no imputation was required.",
            "I detected outliers using the IQR method.",
        ],
        "emphasize": "I kept the outliers because expensive cars are valid real-world cases, not necessarily errors.",
        "transition": "After cleaning, I moved to feature engineering.",
    },
    {
        "title": "Slide 7: Feature Engineering",
        "opening": "Feature engineering means creating or modifying features so the model can learn better.",
        "key": [
            "I renamed vehicle_age to age.",
            "I created a new feature called power_to_engine.",
        ],
        "emphasize": "This feature helps capture how powerful a car is compared to its engine size.",
        "transition": "Once features were prepared, I studied which features were most useful.",
    },
    {
        "title": "Slide 8: Feature Selection",
        "opening": "For feature selection, I used a correlation heatmap.",
        "key": [
            "Correlation helps us understand how strongly numerical features are related to the selling price.",
        ],
        "emphasize": "Features like max_power, engine, and age were important indicators of resale value.",
        "transition": "Based on the prepared features, I trained regression models.",
    },
    {
        "title": "Slide 9: Model Building",
        "opening": "I trained two models: Linear Regression and Random Forest.",
        "key": [
            "Linear Regression was used as a baseline.",
            "Random Forest was selected as the final model.",
        ],
        "emphasize": "Random Forest was used because it can handle nonlinear patterns and complex relationships better than a simple linear model.",
        "transition": "Now let’s look at how well the final model performed.",
    },
    {
        "title": "Slide 10: Model Evaluation",
        "opening": "This slide shows the performance of the Random Forest model.",
        "key": [
            "The model achieved an MAE of about ₹1.02 lakh.",
            "It achieved an RMSE of about ₹2.26 lakh and an R² score of 0.932.",
        ],
        "emphasize": "MAE means average error, RMSE penalizes bigger errors more, and R² tells how much variation the model explains.",
        "transition": "To understand the results visually, I plotted prediction graphs.",
    },
    {
        "title": "Slide 11: Visualization of Results",
        "opening": "These graphs help us see how the model behaves.",
        "key": [
            "The residual plot shows the difference between actual and predicted prices.",
            "The scatter plot compares actual values with predicted values.",
        ],
        "emphasize": "Most predictions are close to the actual values, which shows the model is performing well.",
        "transition": "From these results, I identified a few important insights.",
    },
    {
        "title": "Slide 12: Insights",
        "opening": "The model gave some useful insights about car price prediction.",
        "key": [
            "It performs better for low and mid-range cars because there are more examples of those cars in the dataset.",
        ],
        "emphasize": "Higher-priced cars may have larger errors because premium cars are fewer and more varied.",
        "transition": "Next, I’ll show a few sample predictions made by the model.",
    },
    {
        "title": "Slide 13: Sample Predictions",
        "opening": "This slide shows some actual and predicted price examples.",
        "key": [
            "We can see that the predicted values are quite close to the actual selling prices.",
        ],
        "emphasize": "This shows that the model is learning useful patterns from the data rather than making random guesses.",
        "transition": "After training the model, I also planned how it could be deployed.",
    },
    {
        "title": "Slide 14: Deployment Plan",
        "opening": "For deployment, I saved the trained model using pickle.",
        "key": [
            "The Flask app loads the model and feature columns.",
            "It accepts user inputs, converts them into the correct format, and predicts the price.",
        ],
        "emphasize": "Matching the input columns with the model columns is important because the model expects the same feature structure used during training.",
        "transition": "The next slide shows the expected web app output.",
    },
    {
        "title": "Slide 15: Expected Output",
        "opening": "This is the expected user flow of the web application.",
        "key": [
            "The user enters car details like age, kilometers, mileage, engine, brand, fuel type, and transmission.",
        ],
        "emphasize": "The app returns the predicted resale price in rupee format, making it easy for users to understand.",
        "transition": "Now I’ll conclude the project.",
    },
    {
        "title": "Slide 16: Conclusion",
        "opening": "To conclude, this project successfully predicts used-car resale prices using machine learning.",
        "key": [
            "Random Forest gave strong performance with an R² score of about 0.93.",
        ],
        "emphasize": "The project has real-world use because car resale pricing is common in online automobile marketplaces.",
        "transition": "Finally, I’ll mention some possible future improvements.",
    },
    {
        "title": "Slide 17: Future Work",
        "opening": "There are several ways this project can be improved further.",
        "key": [
            "More data, location-based features, service history, ownership details, and image-based car condition analysis can improve accuracy.",
        ],
        "emphasize": "The model can also be deployed online so users can access it easily.",
        "transition": "Overall, this project shows how machine learning can support fair and practical resale price estimation.",
    },
]

concepts = [
    ("What is regression?", [
        "Regression is a machine learning task where we predict a continuous number.",
        "In this project, the output is not a category; it is a price value.",
    ]),
    ("Why Random Forest?", [
        "Random Forest combines many decision trees and averages their predictions.",
        "It works well when relationships are not simple or linear.",
        "Used-car price depends on many interacting factors, so Random Forest is a good choice.",
    ]),
    ("What is MAE?", [
        "MAE means Mean Absolute Error.",
        "It tells the average difference between actual and predicted price.",
        "Lower MAE is better.",
    ]),
    ("What is RMSE?", [
        "RMSE also measures prediction error.",
        "It gives more penalty to large mistakes.",
        "Lower RMSE is better.",
    ]),
    ("What is R² Score?", [
        "R² tells how well the model explains variation in the target price.",
        "A score of 0.932 means the model explains about 93% of the price variation.",
        "Closer to 1 is better.",
    ]),
    ("Why were outliers kept?", [
        "Outliers were not removed because expensive cars can be real cases.",
        "Removing them could make the model weak for premium cars.",
        "They were retained to preserve real-world variation.",
    ]),
    ("Why was feature engineering done?", [
        "Raw data may not always give the best information directly.",
        "Feature engineering creates more meaningful inputs for the model.",
        "For example, power_to_engine gives an idea of performance efficiency.",
    ]),
]

viva = [
    ("What is the aim of your project?", "The aim is to predict the resale price of used cars using machine learning based on features like age, kilometers driven, mileage, engine, power, brand, fuel type, and transmission."),
    ("Why is this a regression problem?", "Because the output is a continuous numerical value, which is the car selling price."),
    ("Which dataset did you use?", "I used the CarDekho used-car dataset with around 15,411 records."),
    ("Which model performed best?", "Random Forest Regressor performed best, with an R² score of about 0.932."),
    ("Why did you use Random Forest?", "Random Forest handles nonlinear relationships well and can capture complex patterns between car features and resale price."),
    ("What does MAE mean?", "MAE is the average absolute difference between actual and predicted prices. It tells the average prediction error."),
    ("Why did you keep outliers?", "Because high-priced cars can be genuine luxury vehicles. Removing them would reduce real-world representation."),
    ("What feature engineering did you do?", "I renamed vehicle_age to age and created power_to_engine using max power divided by engine capacity."),
    ("What is one-hot encoding?", "One-hot encoding converts categorical values like fuel type or brand into numerical columns so the ML model can use them."),
    ("How can this project be improved?", "It can be improved by adding more data, location, ownership history, service records, car condition, and image-based prediction."),
]

pitch = (
    "This project predicts the resale value of used cars using machine learning. "
    "I used the CarDekho dataset, cleaned the data, engineered useful features, and compared regression models. "
    "Random Forest gave the best performance with an R² score of about 0.93, showing that the model can explain most of the price variation. "
    "The project is practically useful for buyers, sellers, and online car marketplaces because it helps estimate fair resale prices. "
    "In the future, the model can be improved with more data, car images, and online deployment."
)


def shade_cell(cell, fill):
    tc_pr = cell._tc.get_or_add_tcPr()
    shd = OxmlElement("w:shd")
    shd.set(qn("w:fill"), fill)
    tc_pr.append(shd)


def set_cell_margins(cell, top=100, start=100, bottom=100, end=100):
    tc = cell._tc
    tc_pr = tc.get_or_add_tcPr()
    tc_mar = tc_pr.first_child_found_in("w:tcMar")
    if tc_mar is None:
        tc_mar = OxmlElement("w:tcMar")
        tc_pr.append(tc_mar)
    for m, v in {"top": top, "start": start, "bottom": bottom, "end": end}.items():
        node = tc_mar.find(qn(f"w:{m}"))
        if node is None:
            node = OxmlElement(f"w:{m}")
            tc_mar.append(node)
        node.set(qn("w:w"), str(v))
        node.set(qn("w:type"), "dxa")


def set_cell_text(cell, text, bold=False, color=TEXT, size=10.5):
    cell.text = ""
    p = cell.paragraphs[0]
    p.paragraph_format.space_after = Pt(0)
    run = p.add_run(text)
    run.bold = bold
    run.font.name = "Aptos"
    run.font.size = Pt(size)
    run.font.color.rgb = color
    set_cell_margins(cell, 120, 120, 120, 120)
    cell.vertical_alignment = WD_CELL_VERTICAL_ALIGNMENT.CENTER


def add_label_para(doc, label, body):
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(2)
    p.paragraph_format.space_after = Pt(2)
    p.paragraph_format.keep_together = True
    r = p.add_run(f"{label}: ")
    r.bold = True
    r.font.color.rgb = BLUE
    r.font.name = "Aptos"
    r.font.size = Pt(10.5)
    b = p.add_run(body)
    b.font.name = "Aptos"
    b.font.size = Pt(10.5)
    b.font.color.rgb = TEXT
    return p


def add_bullet(doc, text, level=0):
    p = doc.add_paragraph(style="List Bullet" if level == 0 else "List Bullet 2")
    p.paragraph_format.space_after = Pt(2)
    p.paragraph_format.left_indent = Inches(0.28 + level * 0.25)
    p.paragraph_format.first_line_indent = Inches(-0.14)
    r = p.add_run(text)
    r.font.name = "Aptos"
    r.font.size = Pt(10.2)
    r.font.color.rgb = TEXT
    return p


def set_heading_style(style, size, color, before=8, after=4):
    style.font.name = "Aptos Display"
    style.font.size = Pt(size)
    style.font.bold = True
    style.font.color.rgb = color
    style.paragraph_format.space_before = Pt(before)
    style.paragraph_format.space_after = Pt(after)
    style.paragraph_format.keep_with_next = True


doc = Document()
section = doc.sections[0]
section.top_margin = Inches(0.7)
section.bottom_margin = Inches(0.7)
section.left_margin = Inches(0.75)
section.right_margin = Inches(0.75)

styles = doc.styles
styles["Normal"].font.name = "Aptos"
styles["Normal"].font.size = Pt(10.5)
styles["Normal"].font.color.rgb = TEXT
styles["Normal"].paragraph_format.space_after = Pt(4)
set_heading_style(styles["Heading 1"], 18, NAVY, 12, 5)
set_heading_style(styles["Heading 2"], 14, BLUE, 8, 4)

# Title page
p = doc.add_paragraph()
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
p.paragraph_format.space_before = Pt(140)
r = p.add_run("Car Price Prediction – Presentation Script")
r.bold = True
r.font.name = "Aptos Display"
r.font.size = Pt(28)
r.font.color.rgb = NAVY

p = doc.add_paragraph()
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
p.paragraph_format.space_before = Pt(12)
r = p.add_run("Predicting Resale Value of Cars")
r.font.name = "Aptos Display"
r.font.size = Pt(17)
r.font.color.rgb = BLUE
r.bold = True

table = doc.add_table(rows=3, cols=2)
table.alignment = WD_ALIGN_PARAGRAPH.CENTER
table.autofit = False
for row in table.rows:
    row.cells[0].width = Inches(1.5)
    row.cells[1].width = Inches(4.2)
labels = [("Project Title", "Predicting Resale Value of Cars"), ("Name", "Name"), ("Course", "Course")]
for i, (label, value) in enumerate(labels):
    set_cell_text(table.cell(i, 0), label, True, NAVY, 10.5)
    set_cell_text(table.cell(i, 1), value, False, TEXT, 10.5)
    shade_cell(table.cell(i, 0), LIGHT_BLUE)
    shade_cell(table.cell(i, 1), "FFFFFF")

p = doc.add_paragraph()
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
p.paragraph_format.space_before = Pt(22)
r = p.add_run("Prepared for presentation practice and viva revision")
r.font.name = "Aptos"
r.font.size = Pt(10)
r.font.color.rgb = MUTED

doc.add_page_break()

doc.add_heading("Slide-wise Explanation", level=1)
intro = doc.add_paragraph()
intro.add_run("Use this as a speaking guide: keep the meaning, but speak naturally in your own words.").font.color.rgb = MUTED

for slide in slides:
    if slide["title"] in {"Slide 6: Data Cleaning", "Slide 11: Visualization of Results", "Slide 16: Conclusion"}:
        doc.add_page_break()
    doc.add_heading(slide["title"], level=2)
    add_label_para(doc, "Opening line", slide["opening"])
    p = doc.add_paragraph()
    p.paragraph_format.space_after = Pt(2)
    p.paragraph_format.keep_with_next = True
    r = p.add_run("Key explanation:")
    r.bold = True
    r.font.color.rgb = BLUE
    r.font.name = "Aptos"
    r.font.size = Pt(10.5)
    for item in slide["key"]:
        add_bullet(doc, item)
    add_label_para(doc, "Important point to emphasize", slide["emphasize"])
    label = "Closing line" if slide["title"].startswith("Slide 17") else "Transition line"
    add_label_para(doc, label, slide["transition"])

doc.add_page_break()
doc.add_heading("Key Concepts to Explain Clearly", level=1)
for title, items in concepts:
    doc.add_heading(title, level=2)
    for item in items:
        add_bullet(doc, item)

doc.add_page_break()
doc.add_heading("Viva Questions and Answers", level=1)
for idx, (question, answer) in enumerate(viva, 1):
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(5)
    p.paragraph_format.space_after = Pt(1)
    r = p.add_run(f"{idx}. {question}")
    r.bold = True
    r.font.name = "Aptos"
    r.font.size = Pt(10.8)
    r.font.color.rgb = NAVY
    add_label_para(doc, "Answer", answer)

doc.add_heading("Conclusion Pitch (30 seconds)", level=1)
p = doc.add_paragraph()
p.paragraph_format.space_before = Pt(4)
p.paragraph_format.space_after = Pt(0)
p.paragraph_format.line_spacing = 1.08
r = p.add_run(pitch)
r.font.name = "Aptos"
r.font.size = Pt(10.8)
r.font.color.rgb = TEXT

for section in doc.sections:
    footer = section.footer
    p = footer.paragraphs[0]
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = p.add_run("Car Price Prediction – Presentation Script")
    run.font.name = "Aptos"
    run.font.size = Pt(8)
    run.font.color.rgb = MUTED

doc.save(OUTPUT)
print(OUTPUT.resolve())
