from agents.analyst import analyst_node

test_state = {
    'query': 'What are the risks in the Indian EV market?',
    'tasks': [],
    'sources': [
        'URL: https://example.com/1\nCONTENT: India lacks sufficient EV charging infrastructure. Only 1800 public charging stations exist for a country of 1.4 billion people.',
        'URL: https://example.com/2\nCONTENT: Battery costs remain high in India due to import dependency on lithium from China and Australia.',
        'URL: https://example.com/3\nCONTENT: Indian government offers FAME II subsidies but policy uncertainty creates risk for manufacturers.',
    ],
    'summary': '',
    'report': '',
    'status': 'analysing'
}

result = analyst_node(test_state)
print(result['summary'])
print('Status:', result['status'])