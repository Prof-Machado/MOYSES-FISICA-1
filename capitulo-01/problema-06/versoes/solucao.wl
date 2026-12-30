(* Problema 1.6 - Oxigenio no elevador preso *)

(* Dados *)
cabine = {2, 2, 2.5};   (* m, dimensoes da cabine *)
fracaoO2 = 0.21;
nPessoas = 10;

(* Calculo *)
v = (Times @@ cabine) * 1000;   (* L de ar *)
o2 = fracaoO2 * v;
q = 0.5 * 15 * fracaoO2 * 0.15;   (* L de O2 absorvido por minuto, por pessoa *)
t = 0.10 * o2 / (nPessoas * q);

(* Resultado *)
Print["O2 na cabine = ", N[o2, 2], " L, 10% = ", N[0.1 o2, 2], " L"];
Print["consumo por pessoa = ", N[q, 3], " L/min"];
Print["t = ", N[t, 2], " min = ", N[t/60, 2], " h"];
