# Run in a notebook cell AFTER Section 4, using %run -i export_basket_data.py
import json
from pathlib import Path
payload = {
    'source': 'Synthetic notebook demo' if DEMO else 'UCI Online Retail',
    'training_baskets': len(train),
    'support_threshold': float(SUPPORT),
    'products': [
        {'code': str(code), 'name': str(name.get(code, code)), 'frequency': int(count)}
        for code, count in counts.most_common()
    ],
    'rules': [
        {'antecedent': [str(x) for x in a], 'consequent': str(b),
         'support': float(s), 'confidence': float(c), 'lift': float(l)}
        for a, b, s, c, l in rules
    ]
}
path = Path('basket_data.json')
path.write_text(json.dumps(payload, ensure_ascii=False, allow_nan=False), encoding='utf-8')
print(f'Exported {len(payload["products"]):,} products and {len(payload["rules"]):,} rules to {path.resolve()}')
