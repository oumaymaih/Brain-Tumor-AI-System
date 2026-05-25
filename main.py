from core.orchestrator import run_pipeline


IMAGE_PATH = (
    "data/uploads/classification_test/glioma.jpg"
)

if __name__ == "__main__":

    result = run_pipeline(IMAGE_PATH)

    print("\n")
    print("=" * 60)
    print("🧠 FINAL MEDICAL AI RESULT")
    print("=" * 60)

    # ====================================================
    # CLASSIFICATION
    # ====================================================
    print("\n📌 CLASSIFICATION RESULT")
    print("-" * 40)

    classification = result["classification"]

    print(f"Tumor Present : {classification['tumor_present']}")
    print(f"Tumor Type    : {classification['tumor_type']}")
    print(f"Confidence    : {classification['confidence']:.4f}")

    # ====================================================
    # SEGMENTATION
    # ====================================================
    print("\n🩻 SEGMENTATION RESULT")
    print("-" * 40)

    segmentation = result["segmentation"]

    print(f"Mask Path     : {segmentation['mask_path']}")
    print(f"Pixel Spacing : {segmentation['pixel_spacing']}")

    # ====================================================
    # AGGREGATION
    # ====================================================
    print("\n📊 AGGREGATED MEASUREMENTS")
    print("-" * 40)

    aggregation = result["aggregated_result"]

    print(f"Tumor Area        : {aggregation['area']}")
    print(f"Max Diameter (mm) : {aggregation['max_diameter_mm']:.2f}")
    print(f"Tumor Location    : {aggregation['location']}")

    # ====================================================
    # MEDICAL REPORT
    # ====================================================
    print("\n📄 MEDICAL REPORT")
    print("-" * 40)

    report = result["medical_report"]

    print("\nFindings:")
    print(report["findings"])

    print("\nImpression:")
    print(report["impression"])

    print("\nRecommendations:")

    for idx, recommendation in enumerate(
        report["recommendations"],
        start=1
    ):
        print(f"{idx}. {recommendation}")


    print("\n📁 GENERATED REPORTS")
    print("-" * 40)

    print(f"JSON Report : {result['json_report_path']}")
    print(f"TXT Report  : {result['txt_report_path']}")

    print("\n")
    print("=" * 60)
    print("✅ PIPELINE EXECUTED SUCCESSFULLY")
    print("=" * 60)
