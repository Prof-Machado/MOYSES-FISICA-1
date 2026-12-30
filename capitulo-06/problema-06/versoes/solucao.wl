(* Problema 6.6 - O Pao na Balanca *)

(* Dados *)
m = 0.5;
g = 9.8;
k = m g/0.01;

(* Calculo *)
y = (m g + Sqrt[(m g)^2 + 2 k m g*1.0])/k;

(* Resultado *)
Print["k = ", N[k, 3], " N/m"];
Print["y = ", N[y*100, 3], " cm"];
