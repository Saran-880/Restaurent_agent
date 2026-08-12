from fastmcp import FastMCP

mcp = FastMCP('Restuarent')

@mcp.tool
def menu():
    ''' The available food items provided by restaurent'''
    items = ['Pizza',"Burger","Cola"]
    return items

@mcp.tool
def location():
    '''The location of the restaurent'''
    locations =['Hyderabad','Banglore','Chennai']
    return locations

if __name__ == "__main__":
    mcp.run(transport='streamable-http',port=5001,host='0.0.0.0')

