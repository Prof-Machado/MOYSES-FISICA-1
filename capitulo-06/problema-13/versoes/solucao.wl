(* Problema 6.13 - Bloco Contra a Mola *)

(* Dados *)
m = 5.0;
g = 9.8;
k = 250.0;
v = 1.0;
mc = 0.5;
me = 0.6;

(* Calculo *)
E0 = 0.5 m v^2;
x = (-mc m g + Sqrt[(mc m g)^2 + 2 k E0])/k;
Wd = mc m g x;

(* Resultado *)
Print["(a) x = ", N[x*100, 3], " cm"];
Print["(b) kx = ", N[k*x, 3], " N < ", N[me*m*g, 3], " N"];
Print["(c) ", N[Wd, 3], " J de ", N[E0, 3], " J = ", N[100*Wd/E0, 3], "%"];
