
from flask import Blueprint, request                  
                                                      
from controllers.cachorro_controllers import create_cachorro, get_cachorro
                                                      

cachorro_routes = Blueprint('cachorro_routes', __name__)    
                                                      

@cachorro_routes.route('/Cachorro', methods=['GET'])
def cachorro_get():
    return get_cachorro()

@cachorro_routes.route('/Cachorro', methods=['POST'])       
def cachorro_post():                                    
    cachorro_data = request.json                         
    return create_cachorro(request.json)                 
