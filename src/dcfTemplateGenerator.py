from crdclib import crdclib
import pandas as pd
import argparse
import json

# Template fields, in order:
# guid, md5, size, acl, authz, urls
# mapping template:dh_api field
# guid: file_id, md5: md5sum, size:file_size
# acl, authz need to be generated, urls is unknown
# phs can be obtained from study.phs_accession but does NTO have consent group
# consent group from participant_study_participant_id?
# guid: dg.4DFC/0009a48b-eaaf-533f-82a7-a347bc30d6be
# acl:  ["phs761234.c1"]
# authz: ["/programs/phs761234.c1"]
# urls:  S3 bucket location of the file.  Not known until after submission completion

def subQuery(submissionid, tier):
    query = """
    query getSubmissionNodes(
        $_id: String!, 
        $nodeType: String!, 
        $status: String, 
        $first: Int, 
        $offset: Int  ){   
        getSubmissionNodes(     
            submissionID: $_id    
            nodeType: $nodeType     
            status: $status     
            first: $first     
            offset: $offset     
        ) {     
            total     
            IDPropName     
            properties     
            nodes {       
            nodeID         
            nodeType         
            status         
            props     }   } } 
            
    """
    
    vars = {"_id":submissionid, "nodeType": "file", "status": "All", "first": 10, "offset": 0}
    tierstuff = crdclib.dhAPICreds(tier=tier)
    queryres = crdclib.dhApiQuery(url=tierstuff['url'], apitoken=tierstuff['token'], query=query,variables=vars)
    
    #print(queryres)
    queryres = queryres['data']['getSubmissionNodes']
    props = queryres['properties']
    info = queryres['nodes']
    #print(f"Type: {type(info)}\n{info}")
    proplist = []
    for entry in queryres['nodes']:
        #print(entry['props'])
        proplist.append(json.loads(entry['props']))
    full_df = pd.DataFrame(proplist)
    
    print(full_df.columns)
    
subQuery("c70f6940-8bac-43ef-a5ac-cc9ff55cc354", 'prod')