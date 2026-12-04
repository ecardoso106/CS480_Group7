use group_7;
-- Queries 1-6 done by Kike, query 6 modified by Elizabeth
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

-- Q3 (QR5): List payment totals per case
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
-- Q6 (C11, C12): Delete a lawyer through a foreign key and show what ON DELETE CASCADE does
-- law_practice_area has ON DELETE CASCADE, so deleting lawyer 20 also deletes their practice area.
-- Lawyer 20 has no cases, so the RESTRICT rule on case_lawyer does not block it.
-- ROLLBACK undoes the delete so the rest of the queries use the full data.
START TRANSACTION;

SELECT * FROM law_practice_area WHERE lawyer_id = 20;   -- before: 1 row

DELETE FROM lawyer
WHERE lawyer_id = 20;

SELECT * FROM law_practice_area WHERE lawyer_id = 20;   -- after: 0 rows (cascaded)

ROLLBACK;

-- insertion clause to add back to case_client table
-- INSERT INTO case_client (case_number, client_id, role) VALUES (1022, 12, 'Injured Party');

-- Queries 7-12 done by Aiden, query 9 modified by Elizabeth
-- Q7 (QR2): List all case files created each month by case type
CREATE OR REPLACE VIEW monthly_cases AS
SELECT DATE_FORMAT(open_date, '%Y-%m') AS Month,
Case_type, COUNT(*) AS Number_of_Cases
FROM cases
GROUP BY DATE_FORMAT(open_date, '%Y-%m'), case_type;

SELECT *
FROM monthly_cases
ORDER BY Month, case_type;

-- Q8 (QR4): Cases that have more than 50% remaining balance unpaid
SELECT case_number, case_type, total_fee,
       total_fee - COALESCE((
           SELECT SUM(p.amount)
           FROM payment AS p
           WHERE p.case_number = c.case_number
       ), 0) AS Remaining_Balance
FROM cases AS c
HAVING Remaining_Balance > total_fee * 0.50;

-- Q9 (QR5): Count the number of documents within each case, showing cases with more than one document
SELECT c.case_number, c.case_type,
       COUNT(d.document_id) AS Number_of_Documents
FROM cases AS c
LEFT JOIN document AS d
ON c.case_number = d.case_number
GROUP BY c.case_number, c.case_type
HAVING COUNT(d.document_id) > 1;

-- Q10 (QR6): Each client's most recent payment towards their balance
SELECT client_id, Client_Name, case_number, case_type, amount, payment_date
FROM (
    SELECT c.client_id, c.name AS Client_Name, p.case_number, ca.case_type,
           p.amount, p.payment_date,
           ROW_NUMBER() OVER (
               PARTITION BY c.client_id
               ORDER BY p.payment_date DESC, p.payment_number DESC
           ) AS Payment_Rank
    FROM client AS c
    JOIN payment AS p ON c.client_id = p.client_id
    JOIN cases AS ca ON p.case_number = ca.case_number
) AS Recent_Payments
WHERE Payment_Rank = 1;

-- Q11 (QR9): Find clients by name
SELECT client_id, name, email
FROM client
WHERE name LIKE '%Lopez%';

-- Q12 (QR10): Reassign a case from one lawyer to another
START TRANSACTION;

UPDATE case_lawyer
SET lawyer_id = 2,
    date_assigned = CURRENT_DATE
WHERE case_number = 1001
AND lawyer_id = 1;
COMMIT;
SELECT *
FROM case_lawyer
WHERE case_number = 1001;
