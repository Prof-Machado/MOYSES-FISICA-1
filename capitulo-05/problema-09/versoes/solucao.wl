(* Problema 5.9 -- Maquina de Atwood *)
(* Moyses Nussenzveig, Fisica Basica 1 (4a ed.) *)

(* Dados *)
g = 9.8; mBig = 3.0; mSmall = 2.0;

(* Calculo *)
(* Mg - T = Ma  e  T - mg = ma *)
{aSol, tSol} = {a, t} /. First[
   Solve[{mBig*g - t == mBig*a, t - mSmall*g == mSmall*a}, {a, t}]];

(* Resultado *)
Print["a = ", NumberForm[N[aSol], {4, 3}], " m/s^2"];
Print["T = ", NumberForm[N[tSol], {5, 3}], " N"];
Print["conferencia: Mg - T = ", NumberForm[N[mBig*g - tSol], {4, 3}],
      " = Ma = ", NumberForm[N[mBig*aSol], {4, 3}]];
