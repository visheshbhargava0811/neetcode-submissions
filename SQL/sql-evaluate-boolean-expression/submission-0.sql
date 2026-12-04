-- Write your query below
SELECT 
    e.left_operand ,
    e.operator ,
    e.right_operand , 
    CASE 
        WHEN operator = '=' AND v1.value = v2.value THEN True 
        WHEN operator = '>' AND v1.value > v2.value THEN True 
        WHEN operator = '<' AND v1.value < v2.value THEN True 
        ELSE False 
        END AS value
FROM expressions e
JOIN variables v1 ON v1.name = e.left_operand
JOIN variables v2 ON v2.name = e.right_operand
