UPDATE [Admissions] SET attending_doctor_id = 29 WHERE attending_doctor_id = 3;
UPDATE [Admissions] SET patient_id = 4 WHERE patient_id = 35;

SELECT * FROM doctors
WHERE doctor_id IN (SELECT attending_doctor_id FROM admissions);

SELECT * FROM doctors
WHERE doctor_id NOT IN (SELECT attending_doctor_id FROM admissions);

SELECT * FROM patients
WHERE patient_id IN (
    SELECT patient_id FROM admissions
    WHERE attending_doctor_id NOT IN (SELECT doctor_id FROM doctors)
);