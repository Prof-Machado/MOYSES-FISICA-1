(* Problema 4.9 -- Carro Sem Freio Na Ladeira *)
(* Moyses Nussenzveig, Fisica Basica 1 (4a ed.) *)

(* Dados *)
g = 9.8; sinAlfa = 25/100; L = 100;

(* Calculo *)
v = Sqrt[2 g sinAlfa L];

(* Resultado *)
Print["v = ", NumberForm[v, {4, 2}], " m/s = ", NumberForm[v*3.6, {4, 1}], " km/h"];
