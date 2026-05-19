from agents.searcher import searcher_node

test_state = {
    'query': 'What are the risks in the Indian EV market?',
    'tasks': [
        '1. What are the technological and infrastructure-related risks?',
        '2. How do economic and regulatory factors impact risks?',
        '3. What are the social and environmental risks?'
    ],
    'sources': [],
    'summary': '',
    'report': '',
    'status': 'searching'
}

result = searcher_node(test_state)
print(f"Number of sources found: {len(result['sources'])}")
print(f"Status: {result['status']}")
print('--- First source preview ---')
print(result['sources'][0][:300])