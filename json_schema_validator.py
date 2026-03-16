#!/usr/bin/env python3
"""JSON Schema validator — supports type, required, properties, minimum, maximum, pattern, enum."""
import re
def validate(instance,schema):
    errors=[];_validate(instance,schema,errors,"$");return errors
def _validate(inst,schema,errors,path):
    if "type" in schema:
        type_map={"string":str,"number":(int,float),"integer":int,"boolean":bool,"array":list,"object":dict,"null":type(None)}
        expected=type_map.get(schema["type"])
        if expected and not isinstance(inst,expected):
            if not(schema["type"]=="number" and isinstance(inst,int)):
                errors.append(f"{path}: expected {schema['type']}, got {type(inst).__name__}")
    if "enum" in schema and inst not in schema["enum"]:
        errors.append(f"{path}: {inst} not in {schema['enum']}")
    if "minimum" in schema and isinstance(inst,(int,float)) and inst<schema["minimum"]:
        errors.append(f"{path}: {inst} < minimum {schema['minimum']}")
    if "maximum" in schema and isinstance(inst,(int,float)) and inst>schema["maximum"]:
        errors.append(f"{path}: {inst} > maximum {schema['maximum']}")
    if "pattern" in schema and isinstance(inst,str) and not re.search(schema["pattern"],inst):
        errors.append(f"{path}: doesn't match pattern {schema['pattern']}")
    if "required" in schema and isinstance(inst,dict):
        for r in schema["required"]:
            if r not in inst:errors.append(f"{path}: missing required '{r}'")
    if "properties" in schema and isinstance(inst,dict):
        for k,v in schema["properties"].items():
            if k in inst:_validate(inst[k],v,errors,f"{path}.{k}")
    if "items" in schema and isinstance(inst,list):
        for i,item in enumerate(inst):_validate(item,schema["items"],errors,f"{path}[{i}]")
def main():
    schema={"type":"object","required":["name"],"properties":{"name":{"type":"string"},"age":{"type":"integer","minimum":0}}}
    errs=validate({"name":"Alice","age":30},schema);print(f"Valid: {errs}")
    errs2=validate({"age":-1},schema);print(f"Errors: {errs2}")
if __name__=="__main__":main()
