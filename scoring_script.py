import pandas as pd

def score_submission(submission_path, ground_truth_path):
    sub = pd.read_csv(submission_path)
    gt = pd.read_csv(ground_truth_path)

    merged = sub.merge(gt, on="brand_name")

    # Example scoring: minimize price difference
    score = (merged["price_x"] - merged["price_y"]).abs().mean()

    return score


if __name__ == "__main__":
    score = score_submission(
        "submissions/sample_submission.csv",
        "data/ground_truth.csv"
    )
    print("Score:", score)