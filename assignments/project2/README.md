1) install PostgreSQL https://www.postgresql.org/download/windows/

2) Create TPC-H database in PostgreSQL (pg5 in project brief pdf)
  a) download TPC-H Tools from https://www.tpc.org/tpc_documents_current_versions/current_specifications5.asp
  b) build tpch.vcproj (if encounter error, chatgpt, mine is add /FS to "Properties > C/C++ > Command Line > Additional Options" to fix)
  c) use cmd to generate .tbl files ".\dbgen.exe -s 1"
  d) run tbl_clean.py to remove extra “|” character "python tbl_clean.py"
 
3)  Install pgAdmin4 https://www.postgresql.org/ftp/pgadmin/pgadmin4/v9.1/windows/
  a) Create the "TPC-H" Database
  b) Create Tables Using SQL (pg6 in project brief pdf)
  c) Import .csv Files into PostgreSQL

4) download project from https://github.com/Chihui8199/CZ4031-Project-2/tree/main?tab=readme-ov-file
  - install Graphviz https://graphviz.org/download/ (add Graphviz to system path on setup)
  - pip install -r requirements.txt 
  - Run python project.py 