# SR_deac
Repository pentru activitatea lui Deac Maximilian in cadrul disciplinei Sisteme de recomandare


=== Lab 2 === 

Dataset-ul ales contine informatii despre aproximativ 2.2k laptop-uri. 
Informatiile continute in dataset sunt urmatoarele:
- Nume complet laptop (string/in tabel se regaseste ca Laptop)
- Status (string)
- Brand (string)
- Model (string)
- CPU (string)
- RAM (int)
- Storage (int)
- GPU (string)
- Screen (double/valori reprezentate in inches)
- Touch (string)
- Final Price (double)

=== Lab 3 ===

Datasetul este incarcat in Recombee prin recombee_items. 

Categoriile din dataset incluse sunt Numele laptopului (Laptop), model procesor (CPU), model GPU (GPU sau daca nu e in dataset, il consideram Integrated), capacitate RAM (RAM) si stocare (Storage).

De asemenea, requirements include acum si bibliotecile recombee-api-client si pandas. 


=== Lab 6 ===

Item_id-urile au fost adaugate prin update_csv.py la datasetul local astfel incat sa faca match cu datele din Recombee. 

Au fost generate pentru cei 41 de useri disponibili (40 generati prin + demo user) un total de 1156 de interactiuni. 

Pentru user-ul "demo_user" am generat urmatoarele recomandari bazate pe interactiunile sale:

Se cer 5 recomandari pentru utilizatorul 'demo_user'...
Recomandari pentru 'demo_user':
  1. itemId=item_920 | proprietati={'CPU': 'Intel Evo Core i5', 'Final_Price': 1349.0, 'GPU': 'Integrated', 'Laptop': 'Samsung Galaxy Book2 Pro Intel Evo Core i5-1240P/16GB/512GB SSD/13.3"', 'Storage': 512}
  2. itemId=item_1556 | proprietati={'CPU': 'Intel Evo Core i5', 'Final_Price': 1512.54, 'GPU': 'Integrated', 'Laptop': 'Lenovo ThinkPad T14s Gen 2 Intel Evo Core i5-1135G7/8 GB/256GB SSD/14"', 'Storage': 256}
  3. itemId=item_973 | proprietati={'CPU': 'Intel Core i7', 'Final_Price': 950.53, 'GPU': 'Integrated', 'Laptop': 'ASUS ExpertBook B1 B1502CBA-EJ0426X Intel Core i7-1255U/16GB/512GB SSD/15.6"', 'Storage': 512}
  4. itemId=item_653 | proprietati={'CPU': 'Intel Core i7', 'Final_Price': 884.99, 'GPU': 'Integrated', 'Laptop': 'ASUS ExpertBook B1 B1502CBA-EJ0439W Intel Core i7-1255U/16GB/512GB SSD/15.6"', 'Storage': 512}
  5. itemId=item_1993 | proprietati={'CPU': 'Intel Core i3', 'Final_Price': 563.92, 'GPU': 'Integrated', 'Laptop': 'Lenovo V15 Intel Core i3-1115G4/8 GB/256GB SSD/15.6"', 'Storage': 256}
  
