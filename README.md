# AI Suitability Advisor

A small Python prototype that recommends whether a business requirement needs normal code, analytics, machine learning, deep learning or generative AI.

## Run
Requires Python 3. Run:

```bash
python ai_suitability_advisor.py
```

The program prints a decision, reason, risk and next step for each of 10 requirements. It also prints five lifecycle stages and responsible roles for analytics/AI cases, runs basic assertions and creates `suitability_report.csv`.

## Categories
- **No AI (rules/code):** fixed calculations, validation and sorting.
- **Analytics/BI:** summaries, reports, KPIs and dashboards.
- **Classical ML:** learns from structured data to predict outcomes.
- **Deep Learning:** neural networks for complex inputs such as images.
- **Generative AI:** creates or transforms content such as summaries and answers.

The decision helper itself is rule-based. It does not train an AI model. The categories are recommendations based on the attributes entered, not a replacement for business review.

## Requirements covered
1. PAN format validation
2. Customer cancellation prediction
3. Support email summarisation
4. Product photo defect detection
5. GST calculation
6. Weekly demand forecasting
7. HR policy PDF question answering
8. Invoice sorting
9. Monthly sales dashboard (additional)
10. Unusual expense claims (additional)

## References
1. IBM, What is Artificial Intelligence? https://www.ibm.com/think/topics/artificial-intelligence
2. IBM, What is Machine Learning? https://www.ibm.com/think/topics/machine-learning
3. Google for Developers, ML development phases: https://developers.google.com/machine-learning/managing-ml-projects/phases
4. Google Cloud, MLOps: https://cloud.google.com/architecture/mlops-continuous-delivery-and-automation-pipelines-in-machine-learning
5. scikit-learn, Supervised learning: https://scikit-learn.org/stable/supervised_learning.html

These sources were used for the concept descriptions and lifecycle background. The decision rules in this prototype are a simplified implementation for this assignment.
