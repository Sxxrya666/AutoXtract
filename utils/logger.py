from logging.config import dictConfig
import logging

log_config = {
    'formatters': {
        'simple': ''
    },
    'loggers': {

    }, 
    'handlers': { 
        'stdout': {
            'logger': 'logging.StreamHandler',
            'level': ''
            
            },
        'stderr': {},
        'file': {},
        'email': {},
    } 
}

logger = dictConfig(log_config) 

logger = logging.getLogger('AutoXtract')
    
    