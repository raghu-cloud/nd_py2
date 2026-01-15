from endee.endee_client import Endee
# from vecx.vectorx import VectorX
# Using dev.endee.io backend with raghu token
# Token format: username:api_token:region
client = Endee(token="5lpydzep:0W58FPXUYnpVgQxoNZHTJFSH71gi4jwe:dev")
# client = VectorX(token="5lpydzep:0W58FPXUYnpVgQxoNZHTJFSH71gi4jwe:dev")



print(f"Connected to: {client.base_url}")
print(f"Token: {client.token}")

# Test encryption key generation

# List all indexes
print("\n=== Listing all indexes ===")
indexes = client.list_indexes()
print(f"Found {len(indexes)} indexes")
print(indexes)
# client.delete_index("test_index_l2")

# Test index operations
# print("\n=== Testing Index Operations ===")

# # 1. Create a test index (128 dimensions, cosine similarity)
print("Creating test_index...")
try:
    client.create_index(name="test_index", dimension=128, space_type="cosine")
    print("✓ Index created successfully")
except Exception as e:
    print(f"Index might already exist: {e}")

# 2. Get the index
print("\nGetting test_index...")
idx = client.get_index("test_index")
print(f"✓ Got index: {idx.name} (dimension: {idx.dimension}, space_type: {idx.space_type})")

# 3. Upsert vectors
print("\n=== Upserting vectors ===")
vectors_to_insert = [
    {
        "id": "vec1",
        "vector": [0.1] * 128,  # 128-dimensional vector
        "meta": {"name": "Vector 1", "type": "test"},
        "filter": {"category": "sample", "tag": "important"}
    },
    {
        "id": "vec2",
        "vector": [0.2] * 128,
        "meta": {"name": "Vector 2", "type": "test"},
        "filter": {"category": "sample", "tag": "normal"}
    },
    {
        "id": "vec3",
        "vector": [0.3] * 128,
        "meta": {"name": "Vector 3", "type": "demo"},
        "filter": {"category": "example", "tag": "important"}
    },
    {
        "id": "vec4",
        "vector": [0.4] * 128,
        "meta": {"name": "Vector 4", "type": "demo"},
        "filter": {"category": "example", "tag": "delete_me"}
    }
]

result = idx.upsert(vectors_to_insert)
print(f"✓ {result}")

# # 4. Query similar vectors
print("\n=== Querying vectors (without vectors) ===")
query_vector = [0.15] * 128  # Query vector similar to vec1 and vec2
results = idx.query(vector=query_vector, top_k=3, include_vectors=False)

print(f"Found {len(results)} results:")
for i, res in enumerate(results, 1):
    print(f"\n{i}. ID: {res['id']}")
    print(f"   Similarity: {res['similarity']:.4f}")
    print(f"   Distance: {res['distance']:.4f}")
    print(f"   Meta: {res['meta']}")
    print(f"   Filter: {res.get('filter', {})}")

# 5. Query with vectors included
print("\n=== Querying vectors (with vectors included) ===")
results_with_vectors = idx.query(vector=query_vector, top_k=3, include_vectors=True)
print(f"Found {len(results_with_vectors)} results with vectors:")
for i, res in enumerate(results_with_vectors, 1):
    print(f"\n{i}. ID: {res['id']}")
    print(f"   Similarity: {res['similarity']:.4f}")
    print(f"   Vector length: {len(res.get('vector', []))} dimensions")
    print(f"   First 5 values: {res.get('vector', [])[:5]}")

# 6. Query with filter
# print("\n=== Querying with filter (category='sample') ===")
# filtered_results = idx.query(
#     vector=query_vector, 
#     top_k=5, 
#     filter={"category": "sample"},
#     include_vectors=False
# )
# print(f"Found {len(filtered_results)} results matching filter:")
# for i, res in enumerate(filtered_results, 1):
#     print(f"\n{i}. ID: {res['id']}, Category: {res.get('filter', {}).get('category')}")

# 7. Get a specific vector
print("\n=== Getting specific vector ===")
vec = idx.get_vector("vec1")
print(f"Retrieved vector: {vec['id']}")
print(f"Meta: {vec['meta']}")
print(f"Filter: {vec['filter']}")
print(f"Norm: {vec['norm']}")
print(f"Vector length: {len(vec['vector'])} dimensions")

# 8. Index description
print("\n=== Index Description ===")
info = idx.describe()
print(f"Name: {info['name']}")
print(f"Space Type: {info['space_type']}")
print(f"Dimension: {info['dimension']}")
print(f"Count: {info['count']}")
print(f"Precision: {info['precision']}")
print(f"M: {info['M']}")

# 9. Delete a single vector
print("\n=== Deleting single vector (vec4) ===")
try:
    delete_result = idx.delete_vector("vec4")
    print(f"✓ {delete_result}")
except Exception as e:
    print(f"Delete failed: {e}")

# # 10. Delete vectors with filter
# print("\n=== Deleting vectors with filter (tag='delete_me') ===")
# try:
#     delete_filter_result = idx.delete_with_filter(filter={"tag": "delete_me"})
#     print(f"✓ {delete_filter_result}")
# except Exception as e:
#     print(f"Delete with filter: {e}")

# # 11. Verify deletion by querying again
# print("\n=== Verifying deletions ===")
# all_results = idx.query(vector=[0.1] * 128, top_k=10, include_vectors=False)
# print(f"Remaining vectors in index: {len(all_results)}")
# remaining_ids = [r['id'] for r in all_results]
# print(f"Remaining IDs: {remaining_ids}")

# # 12. Get user information
# print("\n=== Getting user information ===")
# try:
#     user = client.get_user()
#     print(f"✓ User instance created: {user}")
# except Exception as e:
#     print(f"User info: {e}")

# # 13. Test creating another index with different parameters
# print("\n=== Creating another test index (L2 distance) ===")
# try:
#     client.create_index(
#         name="test_index_l2", 
#         dimension=64, 
#         space_type="l2",
#         M=32,
#         ef_con=256
#     )
#     print("✓ L2 index created successfully")
# except Exception as e:
#     print(f"L2 index might already exist: {e}")

# # 14. List indexes again to see both
# print("\n=== Listing all indexes (after creation) ===")
# indexes_updated = client.list_indexes()
# print(f"Total indexes: {len(indexes_updated)}")
# for idx_info in indexes_updated:
#     print(f"  - {idx_info}")

# # 15. Delete the test L2 index (cleanup)
# print("\n=== Deleting test_index_l2 (cleanup) ===")
# try:
#     delete_idx_result = client.delete_index("test_index_l2")
#     print(f"✓ {delete_idx_result}")
# except Exception as e:
#     print(f"Index deletion: {e}")

# print("\n" + "="*50)
# print("✓ All functionality tests completed successfully!")
# print("="*50)
