(* Problema 4.3 -- Cordas E Viga *)
(* Moyses Nussenzveig, Fisica Basica 1 (4a ed.) *)

(* Dados *)
g = 9.8; P = 100 g;

(* Calculo *)
TB = P/(Cos[30 Degree] - Sin[30 Degree]);
C = TB Cos[30 Degree]/Cos[45 Degree];
soma = {-TB Cos[30 Degree] + C Cos[45 Degree], -P - TB Sin[30 Degree] + C Sin[45 Degree]};

(* Resultado *)
Print["T_A = ", Round[P], " N, T_B = ", Round[TB], " N, C = ", Round[C], " N"];
Print["soma das forcas no no = ", NumberForm[N[soma], {9, 9}]];
