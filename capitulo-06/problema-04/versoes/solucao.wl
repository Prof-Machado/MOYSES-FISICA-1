(* Problema 6.4 - Polia Movel e Polia Fixa *)

(* Dados *)
g = 9.8;
m1 = 1.0;
m2 = 2.0;

(* Sistema de Newton *)
mat = {{m2, 1, 0}, {0, -2, m1}, {-0.5, 0, 1}};
vec = {m2 g, -m1 g, 0};
{a2, T, a1} = LinearSolve[mat, vec];

(* Verificacao pela energia *)
x2 = 1.0;
v2 = Sqrt[4 g x2/3];
v1 = v2/2;

(* Resultado *)
Print["Newton: a2 = ", N[a2, 4], " (2g/3 = ", N[2 g/3, 4], "), a1 = ", N[a1, 4], " (g/3), T = ", N[T, 4], " N"];
Print["energia, x2 = 1 m: v2 = ", N[v2, 4], " m/s, v1 = ", N[v1, 4], " m/s"];
