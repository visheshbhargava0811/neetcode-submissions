-- Write your query below
WITH CTE AS(
    SELECT 
    student_id , 
    exam_id , 
    RANK() OVER (PARTITION BY student_id ORDER BY score DESC) as score_rank,
    score 
    FROM exam_results 
) , CTE2 AS(
    SELECT 
        student_id ,
        MIN(exam_id) as exam_id ,
        score 
    FROM CTE
    WHERE score_rank = 1 
    GROUP BY student_id , score
)

SELECT 
    student_id , 
    exam_id , 
    score 
FROM CTE2


