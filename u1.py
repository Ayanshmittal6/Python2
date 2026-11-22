student_date = {
"id1":{"name":"ayansh"," class ":"4"},
"id2":{"name":"ayansh"," class ":"4"},
"id3":{"name":"ayaan"," class ":"2"},
"id4":{"name":"ayush"," class":"1"}
}
result = { }
s_k = [ ]
for student_id , details in student_date.items():
    U_k = (details["name"] ),(details["class"])
if U_k not in s_k():
    s_k.append(U_k)
    result[student_id]=details
for k,v in result.items:
    print((k,":",v))