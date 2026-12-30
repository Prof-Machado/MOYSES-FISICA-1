%% Problema 3.17 -- Pedra Que Cai Do Balao

%% Dados
g = 9.8;
t = 3.0;
angulo = deg2rad(30);

%% Calculo
vy = g*t;
vx = vy*tan(angulo);
altura = g*t^2/2;
distancia_horizontal = vx*t;
velocidade_solo = vy/cos(angulo);

%% Resultado
fprintf('(a) velocidade do balao   = %.2f m/s = %.1f km/h\n', vx, vx*3.6);
fprintf('(b) altura                = %.1f m\n', altura);
fprintf('(c) distancia horizontal  = %.1f m\n', distancia_horizontal);
fprintf('(d) velocidade no solo    = %.1f m/s\n', velocidade_solo);
