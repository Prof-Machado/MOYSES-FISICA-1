%% Problema 3.25 -- A Fumaca Do Trem

%% Dados
v_trem = 120;
angulo = deg2rad(14);

%% Calculo
w = v_trem*tan(angulo);

%% Resultado
fprintf('w = %.1f km/h, soprando do oeste\n', w);
