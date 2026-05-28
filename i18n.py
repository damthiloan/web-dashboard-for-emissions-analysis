LANG_LABELS = {
    "zh_TW": "繁體中文",
    "en": "English",
    "vi": "Tiếng Việt"
}

translations = {
    "page_title": {
        "zh_TW": "🏭 固定污染源排放量儀表板",
        "en": "🏭 Fixed Pollution Emissions Dashboard",
        "vi": "🏭 Bảng điều khiển phát thải nguồn cố định"
    },
    "main_title": {
        "zh_TW": "🏭 固定污染源空氣污染物排放量分析",
        "en": "🏭 Fixed Source Air Pollutant Emissions Analysis",
        "vi": "🏭 Phân tích phát thải chất ô nhiễm không khí nguồn cố định"
    },
    "select_area_label": {
        "zh_TW": "選擇縣市區域:",
        "en": "Select area(s):",
        "vi": "Chọn khu vực:"
    },
    "tab_top10": {
        "zh_TW": "📊 前 10 大總排放量",
        "en": "📊 Top 10 Total Emissions",
        "vi": "📊 Top 10 Tổng phát thải"
    },
    "tab_tsp": {
        "zh_TW": "📈 TSP 綜合分析",
        "en": "📈 TSP Analysis",
        "vi": "📈 Phân tích TSP"
    },
    "tab_co": {
        "zh_TW": "🍰 CO 排放結構對比",
        "en": "🍰 CO Emission Structure Comparison",
        "vi": "🍰 So sánh cơ cấu CO"
    },
    "subheader_top10": {
        "zh_TW": "🔝 總排放量最高的前十大公司",
        "en": "🔝 Top 10 Companies by Total Emissions",
        "vi": "🔝 Top 10 công ty có tổng phát thải cao nhất"
    },
    "label_total_emissions": {
        "zh_TW": "總排放量 (公噸)",
        "en": "Total Emissions (tonnes)",
        "vi": "Tổng phát thải (tấn)"
    },
    "label_company_name": {
        "zh_TW": "公司名稱",
        "en": "Company Name",
        "vi": "Tên công ty"
    },
    "subheader_tsp": {
        "zh_TW": "🔝 前十大公司的總 TSP 排放量與平均防制效率",
        "en": "🔝 Top 10 Companies by Total TSP Emissions and Avg Control Efficiency",
        "vi": "🔝 Top 10 công ty theo tổng phát thải TSP và hiệu suất kiểm soát trung bình"
    },
    "bar_name_total_tsp": {
        "zh_TW": "總 TSP 排放量",
        "en": "Total TSP Emissions",
        "vi": "Tổng phát thải TSP"
    },
    "line_name_avg_eff": {
        "zh_TW": "平均 TSP 防制效率 (%)",
        "en": "Average TSP Control Efficiency (%)",
        "vi": "Hiệu suất kiểm soát TSP trung bình (%)"
    },
    "yaxis_emissions": {
        "zh_TW": "排放量 (公噸)",
        "en": "Emissions (tonnes)",
        "vi": "Phát thải (tấn)"
    },
    "yaxis_efficiency": {
        "zh_TW": "防制效率 (%)",
        "en": "Control Efficiency (%)",
        "vi": "Hiệu suất kiểm soát (%)"
    },
    "subheader_co": {
        "zh_TW": "📊 一氧化碳 (CO) 排放結構對比分析 (最大 vs 最小)",
        "en": "📊 CO Emission Structure Comparison (Max vs Min)",
        "vi": "📊 So sánh cơ cấu phát thải CO (Lớn nhất vs Nhỏ nhất)"
    },
    "pie_max_title": {
        "zh_TW": "**🟢 CO 排放量最大前 5 大廠商 (Top 5 Max)**",
        "en": "**🟢 Top 5 Companies by Highest CO Emissions**",
        "vi": "**🟢 Top 5 công ty phát thải CO cao nhất**"
    },
    "pie_min_title": {
        "zh_TW": "**🟡 CO 排放量最小前 5 大廠商 (Top 5 Min > 0)**",
        "en": "**🟡 Top 5 Companies by Lowest CO Emissions (above 0)**",
        "vi": "**🟡 Top 5 công ty phát thải CO thấp nhất (trên 0)**"
    },
    "warning_no_data": {
        "zh_TW": "查無資料以供顯示。",
        "en": "No data available to display.",
        "vi": "Không có dữ liệu để hiển thị."
    },
    "checkbox_show_table": {
        "zh_TW": "🔍 顯示當前篩選數據表 (詳細資料)",
        "en": "🔍 Show current filtered data table (details)",
        "vi": "🔍 Hiển thị bảng dữ liệu đã lọc hiện tại (chi tiết)"
    },
    "load_error": {
        "zh_TW": "資料載入失敗：{error}",
        "en": "Data loading failed: {error}",
        "vi": "Tải dữ liệu thất bại: {error}"
    }
}


def t(key: str, lang_code: str) -> str:
    return translations.get(key, {}).get(lang_code, key)
