from agents.writer import writer_node

test_state = {
    'query': 'What are the risks in the Indian EV market?',
    'tasks': [],
    'sources': [
        'URL: https://example.com/1\nCONTENT: India lacks sufficient EV charging infrastructure.',
        'URL: https://example.com/2\nCONTENT: Battery costs remain high due to import dependency on lithium.',
        'URL: https://example.com/3\nCONTENT: Indian government offers FAME II subsidies but policy uncertainty creates risk.',
    ],
    'summary': """
    The Indian EV market faces three key risks:
    
    Infrastructure: Only 1800 public charging stations exist for 1.4 billion people.
    
    Cost: High battery costs due to lithium import dependency from China and Australia.
    
    Policy: FAME II subsidies exist but policy uncertainty deters manufacturers.
    """,
    'report': '',
    'status': 'writing'
}

result = writer_node(test_state)
print(result['report'])
print('Status:', result['status'])