(* Problema 3.16 -- O Canhao e a Montanha *)

(* Dados *)
g = 9.8; R = 1000.0; h = 400.0; d = 100.0;

(* Calculo *)
t1 = Sqrt[2 h/g];
vx = R/t1;
t2 = Sqrt[2 (h + d)/g];
OPsimulacao = vx (t1 + t2);
OPformula = R (1 + Sqrt[1 + d/h]);

(* Resultado *)
Print["R = ", R, " m, h = ", h, " m, d = ", d, " m"];
Print["OP (simulacao) = ", NumberForm[OPsimulacao, {6, 2}], " m"];
Print["OP (formula)   = ", NumberForm[OPformula, {6, 2}], " m"];
