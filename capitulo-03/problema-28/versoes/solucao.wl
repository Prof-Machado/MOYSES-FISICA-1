(* Problema 3.28 -- Dois Navios Em Ilheus *)

(* Dados: posicao relativa projetada nos eixos a 45 graus *)
c = Cos[Pi/4];
r[t_] := Norm[{c (28 t - 40), c (4 t + 40)}];

(* Calculo: distancia minima no intervalo t em [0, 3] h *)
{dMin, regra} = NMinimize[{r[t], 0 <= t <= 3}, t];
tMin = t /. regra;
hora = 8 + Floor[tMin];
minuto = Round[60 Mod[tMin, 1]];

(* Resultado *)
Print["t = ", NumberForm[tMin, {4, 3}], " h -> ", hora, " h ", minuto, " min"];
Print["d min = ", NumberForm[dMin, {4, 2}], " milhas = ",
  NumberForm[dMin*1.852, {3, 1}], " km"];
