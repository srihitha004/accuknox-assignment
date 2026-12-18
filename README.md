task - 4 
(https://github.com/srihitha004/k8s-security-scanner)
The hardest part of this project was handling different Kubernetes YAML structures and implementing security checks accurately. Different Kubernetes resources store pod specifications at different levels, so I had to build a common workload extraction mechanism to analyze them consistently. Another challenge was handling security context inheritance between pods and containers, especially when container-level settings override pod-level settings. I addressed this by normalizing the workload structure and applying reusable security rules. This helped make the scanner more reliable and maintainable.

task -5 
(https://github.com/srihitha004/onlinetimetablegenerator_project/blob/main/ttms.sql)
The hardest part of this project was designing and managing the database structure for timetable information. I had to organize data for different semesters, subjects, teachers and classrooms while maintaining consistency between them. The challenging part was managing teacher and classroom availability and ensuring that the same teacher or classroom was not assigned to multiple classes during the same time slot. I worked on structuring the tables, defining primary keys and managing the relationships between the different records to support timetable management efficiently.
