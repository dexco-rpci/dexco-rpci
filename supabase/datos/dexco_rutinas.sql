-- Rutinas de mantenimiento de DEXCO Mejoras PTAR por tipo de equipo.
-- Fuente: DEXPH2-ZB2-NP00044-MP-02 REV A-V2 (programa preventivo) y, donde
-- el MP-02 no detalla, práctica estándar del fabricante (marca/modelo de la
-- ficha técnica). Solo frecuencias mensuales o mayores; máximo 5 rutinas por
-- tipo de equipo. Fecha: 2026-12-22.
--
-- Frecuencias en semanas: M=4, TM=13, SM=26, A=52.
-- Régimen de los pares A/B: A = principal, B = reserva (la reserva se estima
-- en 0 h/día hasta que haya lecturas del HMI).
-- Pendiente: servicio mayor del decantador Alfa Laval por horas (definir el
-- intervalo con el manual del fabricante).
--
-- Idempotente: se puede volver a correr; actualiza nombres y frecuencias.
-- Aplicar: supabase db query --linked -f supabase/datos/dexco_rutinas.sql
--          (o pegar en el SQL Editor del proyecto).

begin;

-- ── Tipos de equipo ─────────────────────────────────────────────────────
insert into public.equipment_classes (code, name, hours_per_day) values
  ('TAMIZ_ESTATICO',      'Tamiz estático tipo J',                       24),
  ('TANQUE',              'Tanque',                                      24),
  ('AGITADOR',            'Mezclador vertical (motorreductor + hélices)',24),
  ('BOMBA_CENTRIF_HORIZ', 'Bomba centrífuga autocebante horizontal',     24),
  ('BOMBA_SUMERGIBLE',    'Bomba sumergible',                            24),
  ('DECANTER',            'Decantador centrífugo',                       24),
  ('TORRE_ENFRIAMIENTO',  'Torre de enfriamiento',                       24),
  ('CAUDALIMETRO',        'Caudalímetro electromagnético',               24),
  ('RADAR_NIVEL',         'Transmisor de nivel radar',                   24),
  ('NIVEL_HIDROST',       'Transmisor de nivel hidrostático',            24),
  ('ANALIZADOR_PH',       'Analizador de pH y temperatura',              24),
  ('TRANSMISOR_TEMP',     'Transmisor de temperatura',                   24),
  ('MANOMETRO',           'Manómetro',                                   24),
  ('PARO_EMERGENCIA',     'Paro de emergencia',                          24),
  ('VALVULA_SOLENOIDE',   'Electroválvula solenoide',                    24)
on conflict (code) do update set name = excluded.name;

-- ── Rutinas (máx. 5 por tipo) ───────────────────────────────────────────
with r(class_code, code, name, weeks) as (values
  -- Tamiz estático Wuxi Holly HLSS-2000
  ('TAMIZ_ESTATICO', 'MALLA',         'Limpieza e inspección de la malla (obstrucciones, roturas, desgaste)', 4),
  ('TAMIZ_ESTATICO', 'MOTORREDUCTOR', 'Revisar motorreductor del tornillo: ruido, temperatura y fugas de aceite', 4),
  ('TAMIZ_ESTATICO', 'ESTRUCTURA',    'Inspección de estructura, anclajes y tornillería', 13),
  ('TAMIZ_ESTATICO', 'CONEX-ELEC',    'Revisar y apretar conexiones eléctricas (tornillo y vibrador)', 13),
  ('TAMIZ_ESTATICO', 'ACEITE',        'Cambio de aceite del motorreductor', 52),
  -- Tanques Solufibras (PRFV)
  ('TANQUE', 'LAVADO',     'Lavado del tanque (sedimentos y natas)', 4),
  ('TANQUE', 'ESTRUCTURA', 'Inspección de estructura, soportes y conexiones', 13),
  ('TANQUE', 'PINTURA',    'Revisión de pintura y corrosión de elementos metálicos', 13),
  ('TANQUE', 'PRFV',       'Inspección del recubrimiento PRFV (grietas, ampollas, filtraciones)', 52),
  -- Mezcladores verticales Wuxi Holly
  ('AGITADOR', 'CORRIENTE',   'Revisión de corriente eléctrica (no sobrepasar corriente de placa)', 4),
  ('AGITADOR', 'APRIETE',     'Apriete de soporte, brida, acople y conexiones eléctricas', 13),
  ('AGITADOR', 'EJE-HELICES', 'Inspección de eje y hélices con el tanque vacío', 26),
  ('AGITADOR', 'ACEITE',      'Cambio de aceite del reductor', 52),
  ('AGITADOR', 'RETENEDORES', 'Cambio de retenedores y rodamientos del reductor', 52),
  -- Bombas centrífugas autocebantes Barnes AE
  ('BOMBA_CENTRIF_HORIZ', 'CORRIENTE',   'Revisión de corriente eléctrica y temperatura de rodamientos', 4),
  ('BOMBA_CENTRIF_HORIZ', 'APRIETE',     'Apriete de anclajes, bridas y conexiones eléctricas', 13),
  ('BOMBA_CENTRIF_HORIZ', 'SELLO',       'Revisar sello mecánico, empaques y O-rings; cambiar si es necesario', 26),
  ('BOMBA_CENTRIF_HORIZ', 'IMPULSOR',    'Inspección del impulsor semiabierto y placa de desgaste', 26),
  ('BOMBA_CENTRIF_HORIZ', 'RODAMIENTOS', 'Cambio de rodamientos del motor', 52),
  -- Bomba sumergible Tsurumi 50NHC22.2
  ('BOMBA_SUMERGIBLE', 'LIMPIEZA',    'Limpieza general de la bomba', 4),
  ('BOMBA_SUMERGIBLE', 'CORRIENTE',   'Revisión de corriente eléctrica (no sobrepasar corriente de placa)', 4),
  ('BOMBA_SUMERGIBLE', 'CONEX-ELEC',  'Revisar y apretar tornillos de conexiones eléctricas', 13),
  ('BOMBA_SUMERGIBLE', 'SELLO',       'Revisar sello mecánico y empaques; cambiar si es necesario', 26),
  ('BOMBA_SUMERGIBLE', 'RODAMIENTOS', 'Cambio de rodamientos según manual del fabricante', 26),
  -- Decantador Alfa Laval ALDEC 28
  ('DECANTER', 'CORREAS',        'Revisar tensión y estado de correas', 4),
  ('DECANTER', 'CORRIENTE',      'Revisión de corriente de motores principal y del tornillo', 4),
  ('DECANTER', 'AMORTIGUADORES', 'Inspección de amortiguadores y anclajes', 13),
  ('DECANTER', 'DESGASTE',       'Inspección de desgaste de tornillo, bowl y boquillas', 26),
  ('DECANTER', 'CAMBIO-CORREAS', 'Cambio de correas', 52),
  -- Torre de enfriamiento Protón PF 200
  ('TORRE_ENFRIAMIENTO', 'PILETA',     'Limpieza de la pileta de agua fría', 4),
  ('TORRE_ENFRIAMIENTO', 'CORRIENTE',  'Revisión de corriente del motor del ventilador', 4),
  ('TORRE_ENFRIAMIENTO', 'RELLENO',    'Inspección y limpieza del relleno y eliminador de gotas', 13),
  ('TORRE_ENFRIAMIENTO', 'VENTILADOR', 'Inspección de aspas, cubo y guarda; lubricación', 13),
  ('TORRE_ENFRIAMIENTO', 'VIBRACION',  'Prueba del interruptor de vibración 100-VSH-01 e inspección de la carcasa PRFV', 26),
  -- Instrumentos Endress+Hauser
  ('CAUDALIMETRO',    'VERIFICACION', 'Verificación por autodiagnóstico y estado de electrodos', 26),
  ('CAUDALIMETRO',    'LAZO',         'Verificación del lazo 4-20 mA', 52),
  ('RADAR_NIVEL',     'ANTENA',       'Limpieza de la antena del radar', 4),
  ('RADAR_NIVEL',     'LAZO',         'Verificación del lazo 4-20 mA', 52),
  ('NIVEL_HIDROST',   'MEMBRANA',     'Limpieza e inspección de la membrana', 13),
  ('NIVEL_HIDROST',   'LAZO',         'Verificación del lazo 4-20 mA', 52),
  ('ANALIZADOR_PH',   'CALIBRACION',  'Calibración con buffer pH 4 y pH 7', 4),
  ('ANALIZADOR_PH',   'SENSOR',       'Cambio del sensor de pH', 26),
  ('ANALIZADOR_PH',   'LAZO',         'Verificación del lazo 4-20 mA', 52),
  ('TRANSMISOR_TEMP', 'PATRON',       'Comparación contra termómetro patrón', 26),
  ('TRANSMISOR_TEMP', 'LAZO',         'Verificación del lazo 4-20 mA', 52),
  -- Instrumentos y elementos de campo
  ('MANOMETRO',         'INSPECCION', 'Inspección: nivel de glicerina, cero y estado de la carátula', 4),
  ('PARO_EMERGENCIA',   'PRUEBA',     'Prueba de funcionamiento del paro de emergencia', 13),
  ('VALVULA_SOLENOIDE', 'FILTRO',     'Limpieza del filtro de línea', 4),
  ('VALVULA_SOLENOIDE', 'BOBINA',     'Revisión de bobina y relé de mando', 13),
  ('VALVULA_SOLENOIDE', 'DIAFRAGMA',  'Cambio del kit de diafragma', 52)
)
insert into public.maintenance_activities (class_id, code, name, interval_weeks)
select c.id, r.code, r.name, r.weeks
from r join public.equipment_classes c on c.code = r.class_code
on conflict (class_id, code) do update
  set name = excluded.name, interval_weeks = excluded.interval_weeks;

-- ── TAG → tipo de equipo (los 37 TAGs del sitio) ────────────────────────
with t(tag_id, class_code, group_key, regime) as (values
  ('100-PS-01',   'TAMIZ_ESTATICO',      null,        'normal'),
  ('100-TK-01',   'TANQUE',              null,        'normal'),
  ('100-TK-04',   'TANQUE',              null,        'normal'),
  ('100-TK-05',   'TANQUE',              null,        'normal'),
  ('100-MX-01',   'AGITADOR',            null,        'normal'),
  ('100-MX-04',   'AGITADOR',            null,        'normal'),
  ('100-MX-05',   'AGITADOR',            null,        'normal'),
  ('100-P-01A',   'BOMBA_CENTRIF_HORIZ', '100-P-01',  'principal'),
  ('100-P-01B',   'BOMBA_CENTRIF_HORIZ', '100-P-01',  'reserva'),
  ('100-P-04A',   'BOMBA_CENTRIF_HORIZ', '100-P-04',  'principal'),
  ('100-P-04B',   'BOMBA_CENTRIF_HORIZ', '100-P-04',  'reserva'),
  ('100-P-05A',   'BOMBA_CENTRIF_HORIZ', '100-P-05',  'principal'),
  ('100-P-05B',   'BOMBA_CENTRIF_HORIZ', '100-P-05',  'reserva'),
  ('100-P-06A',   'BOMBA_CENTRIF_HORIZ', '100-P-06',  'principal'),
  ('100-P-06B',   'BOMBA_CENTRIF_HORIZ', '100-P-06',  'reserva'),
  ('100-P-02B',   'BOMBA_SUMERGIBLE',    null,        'normal'),
  ('100-SD-01',   'DECANTER',            null,        'normal'),
  ('100-TW-01',   'TORRE_ENFRIAMIENTO',  null,        'normal'),
  ('100-FIT-03',  'CAUDALIMETRO',        null,        'normal'),
  ('100-LT-010',  'RADAR_NIVEL',         null,        'normal'),
  ('100-LT-011',  'RADAR_NIVEL',         null,        'normal'),
  ('100-LT-012',  'RADAR_NIVEL',         null,        'normal'),
  ('100-LT-013',  'RADAR_NIVEL',         null,        'normal'),
  ('100-LT-014',  'NIVEL_HIDROST',       null,        'normal'),
  ('100-AIT-03',  'ANALIZADOR_PH',       null,        'normal'),
  ('100-TT-07',   'TRANSMISOR_TEMP',     null,        'normal'),
  ('100-TT-08',   'TRANSMISOR_TEMP',     null,        'normal'),
  ('100-PI-010A', 'MANOMETRO',           null,        'normal'),
  ('100-PI-010B', 'MANOMETRO',           null,        'normal'),
  ('100-PI-012A', 'MANOMETRO',           null,        'normal'),
  ('100-PI-012B', 'MANOMETRO',           null,        'normal'),
  ('100-PI-013A', 'MANOMETRO',           null,        'normal'),
  ('100-PI-013B', 'MANOMETRO',           null,        'normal'),
  ('100-PI-014A', 'MANOMETRO',           null,        'normal'),
  ('100-PI-014B', 'MANOMETRO',           null,        'normal'),
  ('100-HS-01',   'PARO_EMERGENCIA',     null,        'normal'),
  ('100-SV-01',   'VALVULA_SOLENOIDE',   null,        'normal')
)
insert into public.equipment_tags (tag_id, class_id, group_key, regime)
select t.tag_id, c.id, t.group_key, t.regime
from t join public.equipment_classes c on c.code = t.class_code
on conflict (tag_id) do update
  set class_id = excluded.class_id, group_key = excluded.group_key, regime = excluded.regime;

commit;
