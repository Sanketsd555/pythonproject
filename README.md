# CGPA Calculator Dashboard

A modern web-based dashboard for calculating your final CGPA (Cumulative Grade Point Average) from your semester SGPAs (Semester Grade Point Average).

## Features

✨ **Interactive Dashboard**
- Input SGPA values for all 8 semesters (4 years)
- Real-time CGPA calculation
- Color-coded performance indicators
- Professional metrics display

📊 **Analytics & Visualization**
- Bar chart showing SGPA by semester
- Line chart tracking SGPA trends
- Performance statistics (highest, lowest, average)
- Summary table with year-wise breakdown

## How It Works

The calculator computes your **Final CGPA** as the average of all entered semester SGPAs:

```
Final CGPA = (Sum of all SGPAs) / (Number of semesters entered)
```

## Installation

1. **Install Python** (3.8 or higher)

2. **Navigate to the project folder**
   ```bash
   cd c:\Users\LOQ\OneDrive\Desktop\finalpython
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

## Running the Application

Run the Streamlit app with the following command:

```bash
streamlit run cgpa_calculator.py
```

The application will open in your default web browser at `http://localhost:8501`

## Usage

1. **Enter SGPA Values**: Input your SGPA for each semester (values between 0-10)
2. **View Results**: The Final CGPA is calculated automatically
3. **Analyze Performance**: Check the charts and statistics for insights
4. **Export Data**: The summary table can be easily copied or screenshot

## SGPA Scale

- **9.0 - 10.0**: Excellent 🟢
- **8.0 - 8.9**: Very Good 🔵
- **7.0 - 7.9**: Good 🟡
- **6.0 - 6.9**: Average 🟠
- **Below 6.0**: Below Average 🔴

## Features Explanation

### Real-time Calculation
The calculator updates your Final CGPA as soon as you enter or modify any SGPA value.

### Performance Analysis
- **Bar Chart**: Quickly visualize SGPA across semesters
- **Trend Line**: See how your performance changes over time
- **Statistics**: Get quick insights into your best and worst semesters

### Year-wise Organization
SGPAs are organized by academic year for easy tracking:
- Year 1: Semesters 1-2
- Year 2: Semesters 3-4
- Year 3: Semesters 5-6
- Year 4: Semesters 7-8

## System Requirements

- Python 3.8 or higher
- 100 MB free disk space
- Modern web browser

## Troubleshooting

**Issue**: Streamlit not found
- **Solution**: Run `pip install streamlit` again

**Issue**: Port 8501 already in use
- **Solution**: Run `streamlit run cgpa_calculator.py --server.port=8502`

**Issue**: Charts not displaying
- **Solution**: Clear browser cache and refresh the page

## License

Free to use and modify for educational purposes.

## Author

Created for academic excellence and CGPA tracking.

---

**Tips for Better Usage:**
- Enter all 8 semesters for accurate final CGPA calculation
- The dashboard works best in desktop browsers
- Keep the app window open while entering values for real-time updates
