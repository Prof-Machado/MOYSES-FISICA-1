(* Moysés Nussenzveig, Física Básica 1 (4ª ed.) · Problema 9.6 · Transferência De Energia *)

(* Dados *)
lamVals = 10^# & /@ Subdivide[-2, 2, 399];
mmVals = 10^# & /@ Subdivide[-2, 2, 2000];

(* Cálculo *)
f1[l_] := 4*l/(1 + l)^2;
f2[l_] := 16*l/(1 + Sqrt[l])^4;
fx[mpp_] := 16*mpp^2*9/((1 + mpp)^2*(mpp + 9)^2);

f1List = f1 /@ lamVals;
f2List = f2 /@ lamVals;
fxList = fx /@ mmVals;
mmOtimo = mmVals[[Ordering[fxList, -1][[1]]]];

(* Resultado *)
Print["lambda = 9: f direto = ", NumberForm[4*9/100., {10, 3}], "; f com m'' ótimo = ",
  NumberForm[16*9/256., {10, 3}], "; m'' ótimo numérico = ", NumberForm[mmOtimo, {10, 3}],
  " (sqrt 9 = 3)"];

(* Gráfico *)
LogLinearPlot[{f1[l], f2[l]}, {l, 0.01, 100},
  PlotStyle -> {RGBColor[0.51, 0.66, 0.73], RGBColor[0.06, 0.10, 0.14]},
  PlotLegends -> {"(a) choque direto", "(b) com m'' = sqrt(m m')"},
  Epilog -> {RGBColor[0.88, 0.48, 0.12], PointSize[0.015], Point[{1, 1}],
    Text["\[Lambda] = 1: f = 1", {1.5, 0.93}]},
  Frame -> True, FrameLabel -> {"\[Lambda] = m'/m", "fração f da energia"},
  PlotRange -> {Automatic, {0, 1.08}}, GridLines -> Automatic, ImageSize -> 500]
