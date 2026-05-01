const pptxgen = require("pptxgenjs");
const fs = require("fs");
const path = require("path");

const pptx = new pptxgen();
pptx.layout = "LAYOUT_WIDE";
pptx.author = "Codex";
pptx.company = "Academic Project";
pptx.subject = "Predicting Resale Value of Cars";
pptx.title = "Predicting Resale Value of Cars";
pptx.lang = "en-IN";
pptx.theme = {
  headFontFace: "Aptos Display",
  bodyFontFace: "Aptos",
  lang: "en-IN",
};

const OUT = path.join(__dirname, "Predicting_Resale_Value_of_Cars.pptx");
const ASSET = (name) => path.join(__dirname, "deck_assets", name);

const W = 13.333;
const H = 7.5;
const navy = "17324D";
const blue = "2563EB";
const green = "16803C";
const lightBlue = "EAF2FF";
const paleGreen = "EAF8EF";
const text = "1F2937";
const muted = "64748B";
const line = "D7DEE8";
const bg = "F8FAFC";

function addFooter(slide, n) {
  slide.addText(String(n).padStart(2, "0"), {
    x: 12.22,
    y: 7.03,
    w: 0.45,
    h: 0.18,
    fontFace: "Aptos",
    fontSize: 7,
    color: "9AA7B5",
    align: "right",
    margin: 0,
    breakLine: false,
    fit: "shrink",
  });
}

function addTitle(slide, title, kicker) {
  if (kicker) {
    slide.addText(kicker.toUpperCase(), {
      x: 0.65,
      y: 0.36,
      w: 5.4,
      h: 0.22,
      fontFace: "Aptos",
      fontSize: 8,
      bold: true,
      color: blue,
      charSpace: 0.8,
      margin: 0,
      breakLine: false,
      fit: "shrink",
    });
  }
  slide.addText(title, {
    x: 0.65,
    y: 0.66,
    w: 11.55,
    h: 0.56,
    fontFace: "Aptos Display",
    fontSize: 25,
    bold: true,
    color: navy,
    margin: 0,
    breakLine: false,
    fit: "shrink",
  });
  slide.addShape(pptx.ShapeType.line, {
    x: 0.65,
    y: 1.33,
    w: 1.05,
    h: 0,
    line: { color: blue, width: 3 },
  });
}

function bgSlide() {
  const slide = pptx.addSlide();
  slide.background = { color: bg };
  return slide;
}

function bulletList(slide, items, x, y, w, h, opts = {}) {
  const paragraphs = [];
  for (const item of items) {
    paragraphs.push({
      text: item,
      options: {
        bullet: { type: "ul" },
        hanging: 4,
        breakLine: true,
      },
    });
  }
  slide.addText(paragraphs, {
    x,
    y,
    w,
    h,
    fontFace: "Aptos",
    fontSize: opts.fontSize || 17,
    color: opts.color || text,
    margin: 0.02,
    breakLine: false,
    fit: "shrink",
    paraSpaceAfterPt: 8,
    valign: "top",
  });
}

function metric(slide, label, value, x, y, w, color = navy) {
  slide.addText(value, {
    x,
    y,
    w,
    h: 0.52,
    fontFace: "Aptos Display",
    fontSize: 27,
    bold: true,
    color,
    margin: 0,
    breakLine: false,
    fit: "shrink",
  });
  slide.addText(label, {
    x,
    y: y + 0.55,
    w,
    h: 0.28,
    fontFace: "Aptos",
    fontSize: 10,
    bold: true,
    color: muted,
    margin: 0,
    breakLine: false,
    fit: "shrink",
  });
}

function smallChip(slide, label, x, y, w, fill = lightBlue, color = blue) {
  slide.addShape(pptx.ShapeType.roundRect, {
    x,
    y,
    w,
    h: 0.34,
    rectRadius: 0.06,
    fill: { color: fill },
    line: { color: fill },
  });
  slide.addText(label, {
    x: x + 0.08,
    y: y + 0.08,
    w: w - 0.16,
    h: 0.12,
    fontSize: 8.5,
    bold: true,
    color,
    align: "center",
    margin: 0,
    breakLine: false,
    fit: "shrink",
  });
}

function card(slide, x, y, w, h, fill = "FFFFFF") {
  slide.addShape(pptx.ShapeType.roundRect, {
    x,
    y,
    w,
    h,
    rectRadius: 0.08,
    fill: { color: fill },
    line: { color: line, width: 0.8 },
  });
}

function addSectionIcon(slide, label, x, y, fill = lightBlue, color = blue) {
  slide.addShape(pptx.ShapeType.ellipse, {
    x,
    y,
    w: 0.42,
    h: 0.42,
    fill: { color: fill },
    line: { color: fill },
  });
  slide.addText(label, {
    x: x + 0.04,
    y: y + 0.12,
    w: 0.34,
    h: 0.12,
    fontSize: 7,
    bold: true,
    color,
    align: "center",
    margin: 0,
    breakLine: false,
    fit: "shrink",
  });
}

function addImage(slide, name, x, y, w, h, title) {
  if (title) {
    slide.addText(title, {
      x,
      y: y - 0.25,
      w,
      h: 0.18,
      fontFace: "Aptos",
      fontSize: 10.5,
      bold: true,
      color: muted,
      align: "center",
      margin: 0,
      breakLine: false,
      fit: "shrink",
    });
  }
  slide.addImage({ path: ASSET(name), x, y, w, h });
}

function addTwoColSlide(n, title, kicker, left, right) {
  const slide = bgSlide();
  addTitle(slide, title, kicker);
  bulletList(slide, left, 0.85, 1.82, 5.35, 4.7);
  card(slide, 7.0, 1.72, 5.2, 4.95, "FFFFFF");
  bulletList(slide, right, 7.35, 2.1, 4.45, 4.15, { fontSize: 15.5 });
  addFooter(slide, n);
  return slide;
}

// 1. Title
{
  const slide = bgSlide();
  slide.addShape(pptx.ShapeType.rect, { x: 0, y: 0, w: W, h: H, fill: { color: "F8FAFC" }, line: { color: "F8FAFC" } });
  slide.addShape(pptx.ShapeType.rect, { x: 0, y: 0, w: 4.2, h: H, fill: { color: navy }, line: { color: navy } });
  slide.addShape(pptx.ShapeType.arc, { x: 2.1, y: 0.65, w: 2.6, h: 2.6, adjustPoint: 0.25, line: { color: "D8E8FF", transparency: 10, width: 2 }, fill: { color: navy, transparency: 100 } });
  slide.addShape(pptx.ShapeType.line, { x: 0.85, y: 5.45, w: 2.6, h: 0, line: { color: "60A5FA", width: 4 } });
  slide.addText("Predicting\nResale Value\nof Cars", {
    x: 4.85,
    y: 1.38,
    w: 7.35,
    h: 1.8,
    fontFace: "Aptos Display",
    fontSize: 39,
    bold: true,
    color: navy,
    margin: 0,
    breakLine: false,
    fit: "shrink",
  });
  slide.addText("Machine Learning project using the CarDekho dataset", {
    x: 4.9,
    y: 3.38,
    w: 6.4,
    h: 0.35,
    fontSize: 16,
    color: muted,
    margin: 0,
    breakLine: false,
    fit: "shrink",
  });
  slide.addText("Name\nCourse / Institution", {
    x: 4.9,
    y: 5.4,
    w: 3.75,
    h: 0.66,
    fontSize: 14,
    color: text,
    bold: true,
    margin: 0,
    fit: "shrink",
  });
  slide.addText("Academic Evaluation Deck", {
    x: 0.88,
    y: 6.14,
    w: 2.45,
    h: 0.2,
    fontSize: 9,
    bold: true,
    color: "D8E8FF",
    margin: 0,
    breakLine: false,
    fit: "shrink",
  });
  addFooter(slide, 1);
}

// 2. Problem
addTwoColSlide(2, "Problem Statement", "Project Context", [
  "Used-car prices vary by age, usage, fuel, brand, engine capacity, and power.",
  "Manual valuation is inconsistent and often biased by seller expectations.",
  "The project predicts resale price from structured vehicle details.",
], [
  "Relevant to online auto marketplaces such as CarDekho, OLX, and Cars24.",
  "Helps buyers estimate fair prices before negotiation.",
  "Helps sellers set realistic resale prices.",
  "Supports faster and more transparent decision-making.",
]);

// 3. Objectives
{
  const slide = bgSlide();
  addTitle(slide, "Objectives", "What the project set out to do");
  const items = [
    ["DATA", "Handle missing values and detect outliers"],
    ["FEAT", "Engineer useful predictors from raw vehicle attributes"],
    ["SELECT", "Study feature relationships using correlation"],
    ["MODEL", "Build regression models for price prediction"],
    ["EVAL", "Evaluate accuracy using MAE, RMSE, and R²"],
  ];
  items.forEach((it, idx) => {
    const y = 1.7 + idx * 0.86;
    addSectionIcon(slide, it[0], 1.05, y - 0.02);
    slide.addText(it[1], { x: 1.65, y, w: 8.8, h: 0.28, fontSize: 19, color: text, margin: 0, breakLine: false, fit: "shrink" });
  });
  metric(slide, "Evaluation target", "Reliable resale estimate", 8.9, 5.55, 3.1, green);
  addFooter(slide, 3);
}

// 4. Dataset
{
  const slide = bgSlide();
  addTitle(slide, "Dataset Description", "CarDekho dataset");
  metric(slide, "Records", "15,411", 0.9, 1.7, 2.4, blue);
  metric(slide, "Columns before cleaning", "14", 3.55, 1.7, 2.6, navy);
  metric(slide, "Target variable", "selling_price", 6.35, 1.7, 3.0, green);
  bulletList(slide, [
    "Numerical features: age, km driven, mileage, engine, max power, seats.",
    "Categorical features: brand, seller type, fuel type, transmission type.",
    "Target: resale value of the vehicle in Indian rupees.",
  ], 0.95, 3.25, 6.1, 2.45);
  card(slide, 7.55, 3.2, 4.5, 2.25, "FFFFFF");
  smallChip(slide, "Numerical", 7.9, 3.55, 1.35);
  smallChip(slide, "Categorical", 9.45, 3.55, 1.45, paleGreen, green);
  slide.addText("The dataset combines vehicle specifications, usage patterns, ownership channel, and final selling price.", {
    x: 7.9,
    y: 4.15,
    w: 3.8,
    h: 0.82,
    fontSize: 16,
    color: text,
    margin: 0,
    fit: "shrink",
  });
  addFooter(slide, 4);
}

// 5. Initial plan
{
  const slide = bgSlide();
  addTitle(slide, "Initial Plan", "What was planned");
  const steps = ["Data preprocessing", "Feature engineering", "Correlation-based feature selection", "Regression model training", "Flask web app deployment"];
  steps.forEach((s, i) => {
    const x = 0.85 + i * 2.4;
    slide.addShape(pptx.ShapeType.ellipse, { x, y: 2.45, w: 0.58, h: 0.58, fill: { color: i === 4 ? paleGreen : lightBlue }, line: { color: i === 4 ? green : blue } });
    slide.addText(String(i + 1), { x: x + 0.16, y: 2.64, w: 0.25, h: 0.12, fontSize: 9, bold: true, color: i === 4 ? green : blue, align: "center", margin: 0, fit: "shrink" });
    if (i < steps.length - 1) slide.addShape(pptx.ShapeType.line, { x: x + 0.66, y: 2.75, w: 1.54, h: 0, line: { color: line, width: 2 } });
    slide.addText(s, { x: x - 0.2, y: 3.32, w: 1.15, h: 0.55, fontSize: 12.5, bold: true, color: text, align: "center", margin: 0, fit: "shrink" });
  });
  bulletList(slide, [
    "Start with cleaning and exploratory analysis.",
    "Build features that explain price variation.",
    "Compare a simple baseline with a stronger ensemble model.",
    "Save the trained model for local prediction through Flask.",
  ], 1.05, 4.75, 10.3, 1.55, { fontSize: 15.5 });
  addFooter(slide, 5);
}

// 6. Data cleaning
{
  const slide = bgSlide();
  addTitle(slide, "Data Cleaning", "What was done");
  bulletList(slide, [
    "Checked every column for missing values; none were found.",
    "Converted numeric specification columns to proper numeric types.",
    "Used IQR to identify unusual selling-price records.",
    "Retained outliers because premium cars are valid market observations.",
  ], 0.85, 1.65, 4.95, 2.75, { fontSize: 15.5 });
  metric(slide, "Selling-price outliers detected", "1,386", 0.95, 5.3, 3.0, green);
  addImage(slide, "selling_price_outliers.png", 6.0, 1.62, 3.0, 2.45, "Selling price outliers");
  addImage(slide, "km_driven_outliers.png", 9.25, 1.62, 2.85, 2.45, "KM driven outliers");
  slide.addText("Outliers were treated as meaningful examples of luxury, high-power, or unusually priced cars rather than automatic errors.", {
    x: 6.4,
    y: 4.75,
    w: 5.15,
    h: 0.65,
    fontSize: 14.5,
    color: muted,
    margin: 0,
    fit: "shrink",
  });
  addFooter(slide, 6);
}

// 7. Feature engineering
{
  const slide = bgSlide();
  addTitle(slide, "Feature Engineering", "Final implementation");
  card(slide, 0.9, 1.72, 5.35, 4.05, "FFFFFF");
  slide.addText("Created / transformed", { x: 1.22, y: 2.05, w: 4.4, h: 0.25, fontSize: 15, bold: true, color: navy, margin: 0, fit: "shrink" });
  bulletList(slide, [
    "Renamed vehicle_age to age for a cleaner feature name.",
    "Created power_to_engine = max_power / engine.",
    "Used one-hot encoding for categorical variables.",
  ], 1.22, 2.55, 4.55, 1.8, { fontSize: 15.2 });
  card(slide, 7.0, 1.72, 5.15, 4.05, "FFFFFF");
  slide.addText("Dropped for simplification", { x: 7.32, y: 2.05, w: 4.2, h: 0.25, fontSize: 15, bold: true, color: navy, margin: 0, fit: "shrink" });
  bulletList(slide, [
    "Unnamed: 0 was only an index-like column.",
    "car_name and model were high-cardinality identifiers.",
    "Keeping brand retained a useful vehicle identity signal.",
  ], 7.32, 2.55, 4.35, 1.8, { fontSize: 15.2 });
  addFooter(slide, 7);
}

// 8. Feature selection
{
  const slide = bgSlide();
  addTitle(slide, "Feature Selection", "Correlation and multicollinearity");
  addImage(slide, "correlation_heatmap.png", 0.78, 1.55, 6.3, 5.15);
  bulletList(slide, [
    "Correlation heatmap highlighted relationships among numeric variables.",
    "max_power, engine, and age showed strong price relevance.",
    "Highly related variables were reviewed to avoid redundant signals.",
    "Categorical fields were retained through one-hot encoded columns.",
  ], 7.45, 1.9, 4.75, 2.5, { fontSize: 15 });
  metric(slide, "Key predictor", "max_power", 7.55, 5.18, 2.2, blue);
  metric(slide, "Also important", "engine + age", 9.9, 5.18, 2.3, green);
  addFooter(slide, 8);
}

// 9. Model building
{
  const slide = bgSlide();
  addTitle(slide, "Model Building", "Baseline to final model");
  card(slide, 0.95, 1.82, 4.95, 3.8, "FFFFFF");
  slide.addText("Linear Regression", { x: 1.3, y: 2.25, w: 3.8, h: 0.32, fontSize: 20, bold: true, color: navy, margin: 0, fit: "shrink" });
  bulletList(slide, [
    "Used as a baseline model.",
    "Simple and interpretable.",
    "Limited for nonlinear price patterns.",
  ], 1.3, 2.9, 3.85, 1.5, { fontSize: 15 });
  card(slide, 7.2, 1.82, 4.95, 3.8, "FFFFFF");
  slide.addText("Random Forest", { x: 7.55, y: 2.25, w: 3.8, h: 0.32, fontSize: 20, bold: true, color: green, margin: 0, fit: "shrink" });
  bulletList(slide, [
    "Selected as the final model.",
    "Captures nonlinear interactions.",
    "Robust for mixed numerical and encoded categorical data.",
  ], 7.55, 2.9, 3.85, 1.5, { fontSize: 15 });
  slide.addShape(pptx.ShapeType.line, { x: 5.95, y: 3.66, w: 1.05, h: 0, line: { color: blue, width: 3, beginArrowType: "none", endArrowType: "triangle" } });
  addFooter(slide, 9);
}

// 10. Model evaluation
{
  const slide = bgSlide();
  addTitle(slide, "Model Evaluation", "Random Forest performance");
  metric(slide, "Mean Absolute Error", "₹1.02 lakh", 0.92, 1.82, 3.25, blue);
  metric(slide, "Root Mean Squared Error", "₹2.26 lakh", 4.8, 1.82, 3.45, navy);
  metric(slide, "R² Score", "0.932", 8.92, 1.82, 2.5, green);
  slide.addShape(pptx.ShapeType.line, { x: 0.92, y: 3.08, w: 10.6, h: 0, line: { color: line, width: 1 } });
  bulletList(slide, [
    "The final model explains about 93% of price variation in the test set.",
    "Average prediction error is close to one lakh rupees.",
    "RMSE is higher because expensive-car errors are penalized more strongly.",
    "Random Forest substantially improves over the Linear Regression baseline.",
  ], 1.05, 3.75, 10.55, 1.8, { fontSize: 16.3 });
  addFooter(slide, 10);
}

// 11. Visuals
{
  const slide = bgSlide();
  addTitle(slide, "Visualization of Results", "How predictions behave");
  addImage(slide, "residual_distribution.png", 0.88, 1.66, 5.2, 4.1, "Residual distribution");
  addImage(slide, "actual_vs_predicted.png", 7.0, 1.66, 5.0, 4.1, "Actual vs predicted");
  slide.addText("Most residuals cluster near zero, while the scatter plot shows predictions generally tracking actual resale prices.", {
    x: 1.1,
    y: 6.1,
    w: 10.75,
    h: 0.36,
    fontSize: 15,
    color: muted,
    align: "center",
    margin: 0,
    fit: "shrink",
  });
  addFooter(slide, 11);
}

// 12. Insights
{
  const slide = bgSlide();
  addTitle(slide, "Insights", "What the model reveals");
  bulletList(slide, [
    "Model performs strongly for common low-to-mid range vehicles.",
    "Prediction error increases for expensive cars with fewer comparable samples.",
    "Power and engine capacity are major drivers of resale price.",
    "Older vehicles generally show lower expected resale value.",
    "Dataset imbalance explains why premium-car predictions are less stable.",
  ], 0.95, 1.72, 7.0, 3.4, { fontSize: 17 });
  card(slide, 8.35, 1.86, 3.25, 2.7, paleGreen);
  slide.addText("Main takeaway", { x: 8.72, y: 2.28, w: 2.5, h: 0.22, fontSize: 11, bold: true, color: green, align: "center", margin: 0, fit: "shrink" });
  slide.addText("Strong overall fit, with higher uncertainty at the premium end.", {
    x: 8.7,
    y: 2.9,
    w: 2.55,
    h: 0.82,
    fontSize: 18,
    bold: true,
    color: navy,
    align: "center",
    margin: 0,
    fit: "shrink",
  });
  addFooter(slide, 12);
}

// 13. Sample predictions
{
  const slide = bgSlide();
  addTitle(slide, "Sample Predictions", "Actual vs predicted values");
  const rows = [
    ["1", "₹12,80,000", "₹12,38,600"],
    ["2", "₹30,00,000", "₹30,29,450"],
    ["3", "₹2,70,000", "₹2,76,415"],
    ["4", "₹2,65,000", "₹2,65,840"],
    ["5", "₹3,50,000", "₹3,60,093"],
  ];
  const x = 1.2, y = 1.75, w = 10.3;
  const col = [1.0, 4.0, 4.0];
  slide.addShape(pptx.ShapeType.roundRect, { x, y, w, h: 0.48, rectRadius: 0.06, fill: { color: navy }, line: { color: navy } });
  ["Sample", "Actual price", "Predicted price"].forEach((h, i) => {
    slide.addText(h, { x: x + 0.25 + col.slice(0, i).reduce((a, b) => a + b, 0), y: y + 0.15, w: col[i], h: 0.12, fontSize: 10, bold: true, color: "FFFFFF", margin: 0, fit: "shrink" });
  });
  rows.forEach((r, idx) => {
    const yy = y + 0.58 + idx * 0.62;
    slide.addShape(pptx.ShapeType.rect, { x, y: yy, w, h: 0.48, fill: { color: idx % 2 === 0 ? "FFFFFF" : "F1F5F9" }, line: { color: "E2E8F0", width: 0.5 } });
    r.forEach((v, i) => {
      slide.addText(v, { x: x + 0.25 + col.slice(0, i).reduce((a, b) => a + b, 0), y: yy + 0.15, w: col[i], h: 0.12, fontSize: 12.5, color: i === 2 ? green : text, bold: i === 2, margin: 0, fit: "shrink" });
    });
  });
  slide.addText("Examples show predictions staying close to actual prices across multiple vehicle price ranges.", {
    x: 1.2,
    y: 5.65,
    w: 10.3,
    h: 0.3,
    fontSize: 14.5,
    color: muted,
    align: "center",
    margin: 0,
    fit: "shrink",
  });
  addFooter(slide, 13);
}

// 14. Deployment plan
{
  const slide = bgSlide();
  addTitle(slide, "Deployment Plan", "From model file to prediction");
  const steps = [
    ["Pickle files", "Save trained model and feature columns"],
    ["Flask backend", "Load model and transform form inputs"],
    ["Feature row", "Match columns and one-hot categories safely"],
    ["Prediction", "Return resale price in rupee format"],
  ];
  steps.forEach((s, i) => {
    const x = 0.9 + i * 3.0;
    card(slide, x, 2.1, 2.3, 2.2, i === 3 ? paleGreen : "FFFFFF");
    smallChip(slide, String(i + 1), x + 0.25, 2.42, 0.5, i === 3 ? paleGreen : lightBlue, i === 3 ? green : blue);
    slide.addText(s[0], { x: x + 0.25, y: 2.95, w: 1.75, h: 0.24, fontSize: 14.5, bold: true, color: navy, margin: 0, fit: "shrink" });
    slide.addText(s[1], { x: x + 0.25, y: 3.38, w: 1.78, h: 0.5, fontSize: 10.8, color: muted, margin: 0, fit: "shrink" });
    if (i < 3) slide.addShape(pptx.ShapeType.line, { x: x + 2.45, y: 3.2, w: 0.5, h: 0, line: { color: blue, width: 2, endArrowType: "triangle" } });
  });
  addFooter(slide, 14);
}

// 15. Expected output
{
  const slide = bgSlide();
  addTitle(slide, "Expected Output", "Web app flow");
  card(slide, 0.95, 1.65, 4.55, 4.7, "FFFFFF");
  slide.addText("User inputs", { x: 1.3, y: 2.02, w: 3.3, h: 0.25, fontSize: 18, bold: true, color: navy, margin: 0, fit: "shrink" });
  bulletList(slide, [
    "Age, KM driven, mileage",
    "Engine, max power, seats",
    "Brand, fuel, seller, transmission",
  ], 1.35, 2.7, 3.5, 1.35, { fontSize: 14.5 });
  card(slide, 7.4, 1.65, 4.55, 4.7, paleGreen);
  slide.addText("Predicted price", { x: 7.75, y: 2.02, w: 3.3, h: 0.25, fontSize: 18, bold: true, color: green, margin: 0, fit: "shrink" });
  slide.addText("₹5,50,000", { x: 7.75, y: 3.0, w: 3.3, h: 0.62, fontFace: "Aptos Display", fontSize: 34, bold: true, color: navy, align: "center", margin: 0, fit: "shrink" });
  slide.addText("Displayed clearly after the model predicts resale value.", { x: 7.8, y: 4.0, w: 3.15, h: 0.48, fontSize: 13.2, color: muted, align: "center", margin: 0, fit: "shrink" });
  slide.addShape(pptx.ShapeType.line, { x: 5.8, y: 3.92, w: 1.25, h: 0, line: { color: blue, width: 3, endArrowType: "triangle" } });
  addFooter(slide, 15);
}

// 16. Conclusion
{
  const slide = bgSlide();
  addTitle(slide, "Conclusion", "Project outcome");
  bulletList(slide, [
    "The Random Forest model achieved strong predictive performance.",
    "Feature engineering improved the representation of vehicle specifications.",
    "The project shows practical use in real-world resale price estimation.",
    "Saved model files make the solution ready for a Flask-based interface.",
  ], 1.0, 1.9, 7.2, 2.6, { fontSize: 17 });
  metric(slide, "Final R² Score", "0.932", 8.75, 2.1, 2.3, green);
  metric(slide, "Average Error", "₹1.02 lakh", 8.75, 4.0, 2.6, blue);
  addFooter(slide, 16);
}

// 17. Future work
{
  const slide = bgSlide();
  addTitle(slide, "Future Work", "Next improvements");
  const items = [
    ["More data", "Add newer listings and wider market coverage."],
    ["Better features", "Include ownership history, location, and service records."],
    ["Image input", "Explore vehicle image-based condition scoring."],
    ["Online deployment", "Host the Flask app for public access."],
  ];
  items.forEach((it, idx) => {
    const x = idx < 2 ? 1.0 : 7.0;
    const y = idx % 2 === 0 ? 1.78 : 4.05;
    card(slide, x, y, 4.8, 1.45, idx === 3 ? paleGreen : "FFFFFF");
    slide.addText(it[0], { x: x + 0.3, y: y + 0.32, w: 3.4, h: 0.22, fontSize: 17, bold: true, color: idx === 3 ? green : navy, margin: 0, fit: "shrink" });
    slide.addText(it[1], { x: x + 0.3, y: y + 0.82, w: 3.9, h: 0.3, fontSize: 12.5, color: muted, margin: 0, fit: "shrink" });
  });
  addFooter(slide, 17);
}

(async () => {
  for (const asset of [
    "selling_price_outliers.png",
    "km_driven_outliers.png",
    "correlation_heatmap.png",
    "residual_distribution.png",
    "actual_vs_predicted.png",
  ]) {
    if (!fs.existsSync(ASSET(asset))) throw new Error(`Missing asset: ${asset}`);
  }
  await pptx.writeFile({ fileName: OUT });
  console.log(OUT);
})();
