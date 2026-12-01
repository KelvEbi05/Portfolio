"""Prepare the supplied loan application CSVs; preserve unknowns and observed values.

Usage: python scripts/prepare_data.py --source-dir SOURCE --output-dir OUTPUT
Outputs: data/*.csv and analysis/*.csv. Source files are never overwritten.
"""
from pathlib import Path
import argparse, json, hashlib
import pandas as pd
import numpy as np

parser=argparse.ArgumentParser(description=__doc__)
parser.add_argument('--source-dir',type=Path,required=True)
parser.add_argument('--output-dir',type=Path,required=True)
args=parser.parse_args()
SRC=args.source_dir.resolve()
OUT=args.output_dir.resolve()
if OUT==SRC:
    raise ValueError('Use a different output directory to preserve the original sources.')
for folder in ['data','analysis']:
    (OUT/folder).mkdir(parents=True,exist_ok=True)
FILES={'Train':'train_u6lujuX_CVtuZ9i.csv','Test':'test_Y3wMUE5_7gLdaTN.csv'}
raw={k:pd.read_csv(SRC/f,dtype={'Loan_ID':'string','Dependents':'string'}) for k,f in FILES.items()}
CAT=['Gender','Married','Dependents','Education','Self_Employed','Property_Area']
NUM=['ApplicantIncome','CoapplicantIncome','LoanAmount','Loan_Amount_Term','Credit_History']
features=CAT+NUM
audit=[]; checks=[]; bounds={}
for c in NUM[:3]:
    q1,q3=raw['Train'][c].quantile([.25,.75]); bounds[c]=(float(q1-1.5*(q3-q1)),float(q3+1.5*(q3-q1)))
clean=[]
for name,df0 in raw.items():
    df=df0.copy(); df.columns=df.columns.str.strip()
    for c in [c for c in df.columns if pd.api.types.is_string_dtype(df[c])]:
        df[c]=df[c].astype('string').str.strip().replace('',pd.NA)
    for c in NUM: df[c]=pd.to_numeric(df[c],errors='raise')
    assert df.Loan_ID.notna().all() and df.Loan_ID.is_unique
    assert not df.duplicated().any()
    assert (df.ApplicantIncome>=0).all() and (df.CoapplicantIncome>=0).all()
    assert (df.LoanAmount.dropna()>0).all() and (df.Loan_Amount_Term.dropna()>0).all()
    assert set(df.Credit_History.dropna().unique())<={0,1}
    for c in features:
        n=int(df[c].isna().sum())
        audit.append({'Dataset':name,'Field':c,'Rows':len(df),'Missing_Count':n,'Missing_Pct':round(n/len(df)*100,2),'Treatment':'Unknown category' if c in CAT else 'Retained null; observed-only summaries'})
    df['Dataset']=name
    df['Missing_Field_Count']=df[features].isna().sum(axis=1)
    df['Has_Missing_Data']=np.where(df.Missing_Field_Count>0,'Yes','No')
    for c in features: df[c+'_Missing']=df[c].isna().astype(int)
    for c in CAT: df[c]=df[c].fillna('Unknown')
    if name=='Test': df['Loan_Status']=pd.NA
    else: assert set(df.Loan_Status.unique())=={'Y','N'}
    df['Outcome']=df.Loan_Status.map({'Y':'Approved','N':'Not approved'}).fillna('Unlabelled')
    df['Credit_History_Label']=df.Credit_History.map({1:'Recorded 1',0:'Recorded 0'}).fillna('Unknown')
    df['TotalIncome']=df.ApplicantIncome+df.CoapplicantIncome
    df['Coapplicant_Present']=np.where(df.CoapplicantIncome>0,'Positive coapplicant income','Zero coapplicant income')
    df['Income_Band']=pd.cut(df.TotalIncome,[-np.inf,3000,6000,10000,np.inf],labels=['01 | Up to 3,000','02 | 3,001 to 6,000','03 | 6,001 to 10,000','04 | Above 10,000']).astype('string')
    df['Loan_Band']=pd.cut(df.LoanAmount,[-np.inf,100,150,200,np.inf],labels=['01 | Up to 100','02 | Above 100 to 150','03 | Above 150 to 200','04 | Above 200']).astype('string').fillna('Unknown')
    df['Outlier_Field_Count']=sum(((df[c]<bounds[c][0])|(df[c]>bounds[c][1])).astype(int) for c in bounds)
    df['Outlier_Flag']=np.where(df.Outlier_Field_Count>0,'Review','Within training IQR fences')
    df['Completeness']=np.where(df.Missing_Field_Count>0,'Missing source fields','Complete source fields')
    df.to_csv(OUT/'data'/f'{name.lower()}_clean.csv',index=False)
    clean.append(df)
    checks.append({'Dataset':name,'Rows':len(df),'Unique_Loan_IDs':df.Loan_ID.nunique(),'Exact_Duplicates':int(df0.duplicated().sum()),'Missing_Feature_Cells':int(df0[features].isna().sum().sum()),'Rows_With_Missing_Fields':int((df.Missing_Field_Count>0).sum()),'Rows_Flagged_IQR':int((df.Outlier_Field_Count>0).sum())})
all_df=pd.concat(clean,ignore_index=True)
assert all_df.Loan_ID.is_unique and len(all_df)==sum(len(d) for d in raw.values())
all_df.to_csv(OUT/'data'/'applications_clean.csv',index=False)
pd.DataFrame(audit).to_csv(OUT/'analysis'/'missingness_audit.csv',index=False)
pd.DataFrame(checks).to_csv(OUT/'analysis'/'quality_checks.csv',index=False)
train=all_df[all_df.Dataset=='Train'].copy(); test=all_df[all_df.Dataset=='Test'].copy()
train['Approved_Flag']=(train.Outcome=='Approved').astype(int)
groups=[]
for c in CAT+['Credit_History_Label','Income_Band','Loan_Band','Coapplicant_Present','Completeness']:
    for label,g in train.groupby(c,dropna=False,observed=True):
        n=len(g); yes=int(g.Approved_Flag.sum()); p=yes/n; z=1.96; den=1+z*z/n; center=(p+z*z/(2*n))/den; half=z*np.sqrt(p*(1-p)/n+z*z/(4*n*n))/den
        groups.append({'Field':c,'Group':str(label),'Applications':n,'Approved':yes,'Not_Approved':n-yes,'Approval_Rate':p,'Wilson_95_Lower':center-half,'Wilson_95_Upper':center+half,'Small_Group':n<30})
seg=pd.DataFrame(groups); seg.to_csv(OUT/'analysis'/'approval_segments.csv',index=False)
stats=[]
for name,d in [('Train',train),('Test',test)]:
    for c in NUM+['TotalIncome']:
        s=d[c].dropna()
        stats.append({'Dataset':name,'Field':c,'Observed':len(s),'Missing':int(d[c].isna().sum()),'Mean':s.mean(),'Median':s.median(),'P25':s.quantile(.25),'P75':s.quantile(.75),'P95':s.quantile(.95),'Minimum':s.min(),'Maximum':s.max(),'Skew':s.skew()})
pd.DataFrame(stats).to_csv(OUT/'analysis'/'numeric_summary.csv',index=False)
train[NUM+['TotalIncome','Approved_Flag']].corr().to_csv(OUT/'analysis'/'correlations_train.csv')
drift=[]
for c in CAT+['Credit_History_Label']:
    a=train[c].value_counts(normalize=True); b=test[c].value_counts(normalize=True)
    for label in sorted(set(a.index)|set(b.index)):
        drift.append({'Field':c,'Category':label,'Train_Share':a.get(label,0),'Test_Share':b.get(label,0),'Test_Minus_Train_pp':100*(b.get(label,0)-a.get(label,0))})
pd.DataFrame(drift).to_csv(OUT/'analysis'/'train_test_comparison.csv',index=False)


manifest={
 'source_sha256': {f:hashlib.sha256((SRC/f).read_bytes()).hexdigest() for f in FILES.values()},
 'quality_checks': checks,
 'train_rows': len(train), 'test_rows': len(test),
 'approved': int((train.Outcome=='Approved').sum()),
 'not_approved': int((train.Outcome=='Not approved').sum()),
 'approval_rate': float((train.Outcome=='Approved').mean()),
 'outlier_bounds_training': bounds
}
(OUT/'analysis'/'metrics.json').write_text(json.dumps(manifest,indent=2),encoding='utf-8')
print(json.dumps(manifest,indent=2))
print('Prepared files:',OUT)
