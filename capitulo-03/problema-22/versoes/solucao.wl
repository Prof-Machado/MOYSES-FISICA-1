(* Problema 3.22 -- Rodas Ligadas Por Correia *)

(* Dados *)
rpm1 = 540; R1 = 0.30; R2 = 0.20;

(* Calculo *)
w1 = 2 rpm1 2 Pi/60;
v = w1 R1;
w2 = v/R2;

(* Resultado *)
Print["w1 = ", NumberForm[w1, {4, 1}], " rad/s"];
Print["v  = ", NumberForm[v, {4, 2}], " m/s"];
Print["w2 = ", NumberForm[w2, {4, 1}], " rad/s = ",
  NumberForm[w2*60/(2 Pi), {4, 0}], " rpm"];
