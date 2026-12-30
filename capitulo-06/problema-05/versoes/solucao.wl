(* Problema 6.5 - O Estilingue *)

(* Dados *)
g = 9.8;
X = 5.0;
Y = 2.0;
th = 30 Degree;
m = 0.05;
k = 2*100.0;

(* Calculo *)
v0 = Sqrt[g X^2/(2 Cos[th]^2 (X Tan[th] - Y))];
x = v0 Sqrt[m/k];

(* Resultado *)
Print["v0 = ", N[v0, 3], " m/s"];
Print["x = ", N[x*100, 3], " cm"];
