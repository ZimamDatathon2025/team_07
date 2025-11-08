-- This query defines the final cohort for the analysis, incorporating a 'suspicion of infection'
-- event (blood culture followed by antibiotics) to identify sepsis cases. It calculates the time
-- to this event from hospital admission and gathers key patient characteristics and outcomes.

WITH blood_cultures AS (
    -- Find all blood culture events
    SELECT hadm_id, charttime as blood_culture_time
    FROM `physionet-data.mimiciv_3_1_hosp.microbiologyevents`
    WHERE spec_type_desc = 'BLOOD CULTURE'
),
suspicion_of_infection AS (
    -- Define a 'suspicion of infection' event: the first antibiotic administered
    -- within 24 hours after a blood culture was drawn.
    SELECT
        ab.hadm_id,
        MIN(ab.starttime) as suspicion_time
    FROM `physionet-data.mimiciv_3_1_derived.antibiotic` ab
    JOIN blood_cultures bc ON ab.hadm_id = bc.hadm_id
    WHERE ab.starttime BETWEEN bc.blood_culture_time AND TIMESTAMP_ADD(bc.blood_culture_time, INTERVAL 24 HOUR)
    GROUP BY ab.hadm_id
),
betablocker_exposure AS (
    -- Identify patients who received a beta-blocker *before* the suspicion of infection event.
    SELECT
        p.hadm_id,
        1 as on_betablocker
    FROM `physionet-data.mimiciv_3_1_hosp.prescriptions` p
    JOIN suspicion_of_infection soi ON p.hadm_id = soi.hadm_id
    WHERE 
        p.starttime < soi.suspicion_time AND
        (LOWER(p.drug) LIKE '%metoprolol%' OR LOWER(p.drug) LIKE '%atenolol%' OR LOWER(p.drug) LIKE '%carvedilol%' OR LOWER(p.drug) LIKE '%bisoprolol%' OR LOWER(p.drug) LIKE '%propranolol%' OR LOWER(p.drug) LIKE '%labetalol%' OR LOWER(p.drug) LIKE '%esmolol%' OR LOWER(p.drug) LIKE '%nadolol%' OR LOWER(p.drug) LIKE '%nebivolol%')
    GROUP BY p.hadm_id
),
final_cohort AS (
    -- Assemble the final cohort with all necessary data points:
    -- time to suspicion, demographics, comorbidities, and mortality.
    SELECT 
        soi.hadm_id,
        a.admittime,
        soi.suspicion_time,
        COALESCE(bbe.on_betablocker, 0) as on_betablocker,
        TIMESTAMP_DIFF(soi.suspicion_time, a.admittime, HOUR) as time_to_suspicion_hours,
        pat.anchor_age as age,
        c.charlson_comorbidity_index,
        a.hospital_expire_flag
    FROM suspicion_of_infection soi
    JOIN `physionet-data.mimiciv_3_1_hosp.admissions` a ON soi.hadm_id = a.hadm_id
    JOIN `physionet-data.mimiciv_3_1_hosp.patients` pat ON a.subject_id = pat.subject_id
    JOIN `physionet-data.mimiciv_3_1_derived.charlson` c ON a.hadm_id = c.hadm_id
    LEFT JOIN betablocker_exposure bbe ON soi.hadm_id = bbe.hadm_id
    WHERE TIMESTAMP_DIFF(soi.suspicion_time, a.admittime, HOUR) BETWEEN 0 AND 240
)
-- Final aggregation to get summary statistics for the two groups.
SELECT
    on_betablocker,
    COUNT(*) as num_patients,
    -- Time to suspicion stats
    AVG(time_to_suspicion_hours) as avg_time_to_suspicion_hours,
    APPROX_QUANTILES(time_to_suspicion_hours, 100)[OFFSET(50)] as median_time_to_suspicion_hours,
    COUNTIF(time_to_suspicion_hours <= 24) as suspicion_within_24_hours,
    COUNTIF(time_to_suspicion_hours > 24) as suspicion_after_24_hours,
    -- Baseline stats
    AVG(age) as avg_age,
    AVG(charlson_comorbidity_index) as avg_charlson_index,
    -- Mortality stats
    SUM(hospital_expire_flag) as num_deaths,
    (SUM(hospital_expire_flag) * 100.0 / COUNT(*)) as mortality_rate
FROM final_cohort
GROUP BY on_betablocker;
