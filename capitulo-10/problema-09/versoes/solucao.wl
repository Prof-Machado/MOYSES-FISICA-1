(* Problema 10.9 - A Estrela Dupla Sirius *)

(* Dados *)
mA = 2.2; mB = 0.9; r = 19.9;

(* Cálculo *)
T = Sqrt[r^3/(mA + mB)];
rA = mB/(mA + mB)*r;
rB = mA/(mA + mB)*r;

(* Resultado *)
Print["período          = ", N[T, 3], " anos"];
Print["raio de Sirius A = ", N[rA, 3], " UA"];
Print["raio de Sirius B = ", N[rB, 3], " UA"];
