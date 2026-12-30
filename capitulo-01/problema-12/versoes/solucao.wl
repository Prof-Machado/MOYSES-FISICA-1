(* Problema 1.12 - O parsec *)

(* Dados *)
ua = 1.496*^11;   (* m, unidade astronomica *)
c = 3.00*^8;      (* m/s, velocidade da luz *)
diasPorAno = 365.25;

(* Calculo *)
theta = (1/3600) * Degree;        (* rad, 1 segundo de arco *)
pc = ua / theta;                   (* m *)
anoLuz = c * diasPorAno * 86400;   (* m *)

(* Resultado *)
Print["1 pc = ", ScientificForm[N[pc], 3], " m = ", N[pc / anoLuz, 3], " anos-luz"];
