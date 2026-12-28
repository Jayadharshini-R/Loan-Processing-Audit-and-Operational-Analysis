import pandas as pd 
import numpy as np
appl = pd.read_csv(r"C:\Users\darsh\Downloads\DATA_ANALYST\Projects\Bank Loan Processing\bank_loan_applications_sample.csv")
stage = pd.read_csv(r"C:\Users\darsh\Downloads\DATA_ANALYST\Projects\Bank Loan Processing\bank_loan_stage_history_sample.csv")
#clean cloumn names and text
for df in (appl,stage):
    df.columns = df.columns.str.strip().str.lower()
appl["loan_product"] = appl["loan_product"].str.strip().str.title()
stage["stage_name"] = stage["stage_name"].str.strip()
print(appl.head())

#filter dates
appl["application_received_time"]=pd.to_datetime(appl["application_received_time"],errors="coerce")
appl["loan_disbursed_time"]=pd.to_datetime(appl["loan_disbursed_time"],errors="coerce")
print(appl.info())
print(appl[["application_received_time","loan_disbursed_time"]].isna().sum())

#validation
print(appl.shape,stage.shape)
print(appl.isna().sum())
print(stage.groupby("loan_id").size().value_counts())
stage_sum = stage.groupby("loan_id")["elapsed_hours"].sum()
diff = appl.set_index("loan_id")["total_elapsed_hours"] - stage_sum
print(diff.describe())

baseline=appl["total_elapsed_hours"].mean()
hours_to_save = baseline * 0.20
target_hours = baseline * 0.80
print(round(baseline,2),round(hours_to_save,2),round(target_hours,2))

stage_metrics = (stage.groupby("stage_name")
    .agg(records=("loan_id", "count"),
         avg_elapsed=("elapsed_hours", "mean"),
         total_elapsed=("elapsed_hours", "sum"),
         avg_active=("active_work_hours", "mean"),
         total_cost=("stage_cost_inr", "sum")))
stage_metrics["wait_share_pct"] = np.round(
    100 * (stage_metrics["avg_elapsed"] - stage_metrics["avg_active"]) / stage_metrics["avg_elapsed"], 1)
stage_metrics["share_of_time_pct"] = np.round(
    100 * stage_metrics["total_elapsed"] / stage_metrics["total_elapsed"].sum(), 1)
