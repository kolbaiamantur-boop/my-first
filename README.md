# Кардиологические шкалы

Простое приложение на Python для расчета кардиологических шкал CHADS2 и CHA2DS2-VASc.

## Требования

* Python 3.9 или выше

## Использование

Вычисление CHADS2:

```bash
python cardio_scales.py chads2 --age 75 --chf --hypertension
```

Вычисление CHA2DS2-VASc:

```bash
python cardio_scales.py cha2ds2-vasc --age 65 --female --hypertension
```

Параметры являются флагами. Например, `--chf` добавляет балл за сердечную недостаточность.

