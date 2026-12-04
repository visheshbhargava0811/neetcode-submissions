-- Write your query below
WITH CTE AS(
    SELECT 
    student_id , 
    exam_id , 
    RANK() OVER (PARTITION BY student_id ORDER BY score DESC , exam_id ASC) as score_rank,
    score 
    FROM exam_results 
) 
SELECT 
    student_id , 
    exam_id , 
    score 
FROM CTE
WHERE score_rank = 1


