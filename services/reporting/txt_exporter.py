import os
from datetime import datetime

def export_txt_report(result):

    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = f"medical_report_{timestamp}.txt"

    os.makedirs("C:\\Users\\info\\OneDrive\\Desktop\\TumorAI_System\\TumorAI_System\\data\\reports\\txt", exist_ok=True)

    output_path = os.path.join(
        "C:\\Users\\info\\OneDrive\\Desktop\\TumorAI_System\\TumorAI_System\\data\\reports\\txt",
        filename
    )

    classification = result["classification"]
    segmentation = result["segmentation"]
    aggregation = result["aggregated_result"]
    report = result["medical_report"]

    content = f"""
============================================================
MEDICAL AI REPORT
============================================================

CLASSIFICATION
--------------
Tumor Present : {classification['tumor_present']}
Tumor Type    : {classification['tumor_type']}
Confidence    : {classification['confidence']:.4f}

SEGMENTATION
------------
Mask Path     : {segmentation['mask_path']}
Pixel Spacing : {segmentation['pixel_spacing']}

AGGREGATION
-----------
Tumor Area        : {aggregation['area']}
Max Diameter (mm) : {aggregation['max_diameter_mm']:.2f}
Tumor Location    : {aggregation['location']}

MEDICAL REPORT
--------------
Findings:
{report['findings']}

Impression:
{report['impression']}

Recommendations:
"""

    for idx, recommendation in enumerate(
        report["recommendations"],
        start=1
    ):
        content += f"\n{idx}. {recommendation}"

    with open(output_path, "w", encoding="utf-8") as f:

        f.write(content)

    return output_path