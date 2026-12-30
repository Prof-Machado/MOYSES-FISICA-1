(* Problema 3.25 -- A Fumaca Do Trem *)

(* Dados *)
vTrem = 120; ang = 14 Degree;

(* Calculo *)
w = vTrem Tan[ang];

(* Resultado *)
Print["w = ", NumberForm[w, {3, 1}], " km/h, soprando do oeste"];
