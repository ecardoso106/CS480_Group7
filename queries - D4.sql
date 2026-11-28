use group_7;

-- Q1 (QR1): List the beneficiary client IDs and lawyer ID related to one principal applicant case.
SELECT c.client_id as CID, c.name as Name, c_c.role as Role, c_c.case_number as Case_Number, l.lawyer_id as Lawyer_ID
FROM Client as c JOIN case_client as c_c ON c.client_id = c_c.client_id
JOIN case_lawyer as l ON  c_c.case_number = l.case_number
WHERE c_c.case_number = 1001;

-- Q2 (QR3): List all lawyers handling more than 1 case.
SELECT l.name, COUNT(c.case_number) as Number_of_Cases
FROM lawyer as l 
JOIN case_lawyer as c ON l.lawyer_id = c.lawyer_id
GROUP BY c.lawyer_id
HAVING COUNT(c.case_number) > 1;

-- Q3 (QR1): List payment totals per case
SELECT client_id, amount, case_number, SUM(AMOUNT) OVER(PARTITION BY case_number) as Total_Per_Case
FROM payment;

-- Q4 (QR7): Rank lawyers by case numbers in each practice area (Personal injury, immigration)
SELECT lpa.lawyer_id, l.name, lpa.practice_area, cl.case_number,
DENSE_RANK() OVER (PARTITION BY lpa.practice_area
			ORDER BY cl.case_number ASC
		) as 'rank'
FROM law_practice_area as lpa 
JOIN lawyer as l ON lpa.lawyer_id = l.lawyer_id
JOIN case_lawyer as cl ON lpa.lawyer_id = cl.lawyer_id;

-- Q5 (QR8): Lawyers who do not have any cases
SELECT l.name, cl.case_number
FROM lawyer as l
LEFT JOIN case_lawyer as cl ON l.lawyer_id = cl.lawyer_id
WHERE cl.case_number IS NULL
UNION ALL
SELECT l.name, cl.case_number
FROM lawyer as l
RIGHT JOIN case_lawyer as cl ON l.lawyer_id = cl.lawyer_id
WHERE cl.case_number IS NULL;

-- case number 1022
-- Q6 (C11):  Delete client’s case through Client ID (Foreign Key)
DELETE FROM case_client 
WHERE client_id = 12;

-- insertion clause to add back to case_client table
-- INSERT INTO case_client (case_number, client_id, role) VALUES (1022, 12, 'Injured Party');
