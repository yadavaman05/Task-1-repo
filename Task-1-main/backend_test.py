#!/usr/bin/env python3
"""
Backend API Testing for Intern Portal
Tests all backend endpoints to verify functionality
"""

import requests
import json
import sys
from datetime import datetime

# Backend URL from frontend/.env
BACKEND_URL="http://localhost:3000"
API_URL="http://localhost:3000/api"

def test_demo_intern_endpoint():
    """Test GET /api/intern/demo endpoint"""
    print("\n=== Testing Demo Intern Endpoint ===")
    
    try:
        response = requests.get(f"{API_URL}/intern/demo", timeout=10)
        print(f"Status Code: {response.status_code}")
        
        if response.status_code == 200:
            data = response.json()
            print(f"Response: {json.dumps(data, indent=2)}")
            
            # Verify required fields
            required_fields = ['name', 'email', 'referral_code', 'total_donations']
            missing_fields = [field for field in required_fields if field not in data]
            
            if missing_fields:
                print(f"❌ FAIL: Missing required fields: {missing_fields}")
                return False
                
            # Verify specific values
            if data.get('name') != 'Aman Kumar Yadav':
                print(f"❌ FAIL: Expected name 'Aman Kumar Yadav', got '{data.get('name')}'")
                return False
                
            if data.get('email') != 'yadavamanmau@gmail.com':
                print(f"❌ FAIL: Expected email 'yadavamanmau@gmail.com', got '{data.get('email')}'")
                return False
                
            if data.get('referral_code') != 'AMN2024REF':
                print(f"❌ FAIL: Expected referral code 'AMN2024REF', got '{data.get('referral_code')}'")
                return False
                
            if data.get('total_donations') != 15750.0:
                print(f"❌ FAIL: Expected total donations 15750.0, got {data.get('total_donations')}")
                return False
                
            print("✅ PASS: Demo intern endpoint working correctly")
            return True
        else:
            print(f"❌ FAIL: HTTP {response.status_code} - {response.text}")
            return False
            
    except requests.exceptions.RequestException as e:
        print(f"❌ FAIL: Request failed - {str(e)}")
        return False
    except Exception as e:
        print(f"❌ FAIL: Unexpected error - {str(e)}")
        return False

def test_auth_login_endpoint():
    """Test POST /api/auth/login endpoint"""
    print("\n=== Testing Auth Login Endpoint ===")
    
    try:
        test_data = {
            "email": "test@example.com",
            "password": "testpassword123"
        }
        
        response = requests.post(f"{BACKEND_URL}/auth/login", 
                               json=test_data, 
                               timeout=10)
        print(f"Status Code: {response.status_code}")
        
        if response.status_code == 200:
            data = response.json()
            print(f"Response: {json.dumps(data, indent=2)}")
            
            # Verify response structure
            required_fields = ['success', 'message', 'intern_id', 'name']
            missing_fields = [field for field in required_fields if field not in data]
            
            if missing_fields:
                print(f"❌ FAIL: Missing required fields: {missing_fields}")
                return False
                
            if data.get('success') != True:
                print(f"❌ FAIL: Expected success=True, got {data.get('success')}")
                return False
                
            print("✅ PASS: Login endpoint working correctly")
            return True
        else:
            print(f"❌ FAIL: HTTP {response.status_code} - {response.text}")
            return False
            
    except requests.exceptions.RequestException as e:
        print(f"❌ FAIL: Request failed - {str(e)}")
        return False
    except Exception as e:
        print(f"❌ FAIL: Unexpected error - {str(e)}")
        return False

def test_auth_signup_endpoint():
    """Test POST /api/auth/signup endpoint"""
    print("\n=== Testing Auth Signup Endpoint ===")
    
    try:
        test_data = {
            "name": "John Doe",
            "email": "john.doe@example.com",
            "password": "securepassword123"
        }
        
        response = requests.post(f"{BACKEND_URL}/auth/signup", 
                               json=test_data, 
                               timeout=10)
        print(f"Status Code: {response.status_code}")
        
        if response.status_code == 200:
            data = response.json()
            print(f"Response: {json.dumps(data, indent=2)}")
            
            # Verify response structure
            required_fields = ['success', 'message', 'intern_id', 'name']
            missing_fields = [field for field in required_fields if field not in data]
            
            if missing_fields:
                print(f"❌ FAIL: Missing required fields: {missing_fields}")
                return False
                
            if data.get('success') != True:
                print(f"❌ FAIL: Expected success=True, got {data.get('success')}")
                return False
                
            if data.get('name') != test_data['name']:
                print(f"❌ FAIL: Expected name '{test_data['name']}', got '{data.get('name')}'")
                return False
                
            print("✅ PASS: Signup endpoint working correctly")
            return True
        else:
            print(f"❌ FAIL: HTTP {response.status_code} - {response.text}")
            return False
            
    except requests.exceptions.RequestException as e:
        print(f"❌ FAIL: Request failed - {str(e)}")
        return False
    except Exception as e:
        print(f"❌ FAIL: Unexpected error - {str(e)}")
        return False

def test_rewards_endpoint():
    """Test GET /api/rewards endpoint"""
    print("\n=== Testing Rewards Endpoint ===")
    
    try:
        response = requests.get(f"{BACKEND_URL}/rewards", timeout=10)
        print(f"Status Code: {response.status_code}")
        
        if response.status_code == 200:
            data = response.json()
            print(f"Response: {json.dumps(data, indent=2)}")
            
            # Verify it's a list
            if not isinstance(data, list):
                print(f"❌ FAIL: Expected list, got {type(data)}")
                return False
                
            # Verify we have 5 rewards
            if len(data) != 5:
                print(f"❌ FAIL: Expected 5 rewards, got {len(data)}")
                return False
                
            # Verify each reward has required fields
            required_fields = ['id', 'name', 'description', 'threshold', 'icon', 'unlocked']
            for i, reward in enumerate(data):
                missing_fields = [field for field in required_fields if field not in reward]
                if missing_fields:
                    print(f"❌ FAIL: Reward {i} missing fields: {missing_fields}")
                    return False
                    
            # Verify specific badges exist
            badge_names = [reward['name'] for reward in data]
            expected_badges = ['Bronze Badge', 'Silver Badge', 'Gold Badge', 'Diamond Badge', 'Gift Card']
            
            for expected in expected_badges:
                if expected not in badge_names:
                    print(f"❌ FAIL: Missing expected badge: {expected}")
                    return False
                    
            # Verify some are unlocked and some are not
            unlocked_count = sum(1 for reward in data if reward.get('unlocked', False))
            locked_count = len(data) - unlocked_count
            
            if unlocked_count == 0:
                print("❌ FAIL: No rewards are unlocked")
                return False
                
            if locked_count == 0:
                print("❌ FAIL: All rewards are unlocked (should have some locked)")
                return False
                
            print(f"✅ PASS: Rewards endpoint working correctly ({unlocked_count} unlocked, {locked_count} locked)")
            return True
        else:
            print(f"❌ FAIL: HTTP {response.status_code} - {response.text}")
            return False
            
    except requests.exceptions.RequestException as e:
        print(f"❌ FAIL: Request failed - {str(e)}")
        return False
    except Exception as e:
        print(f"❌ FAIL: Unexpected error - {str(e)}")
        return False

def test_recent_donations_endpoint():
    """Test GET /api/donations/recent/demo_intern_id endpoint"""
    print("\n=== Testing Recent Donations Endpoint ===")
    
    try:
        response = requests.get(f"{BACKEND_URL}/donations/recent/demo_intern_id", timeout=10)
        print(f"Status Code: {response.status_code}")
        
        if response.status_code == 200:
            data = response.json()
            print(f"Response: {json.dumps(data, indent=2)}")
            
            # Verify it's a list
            if not isinstance(data, list):
                print(f"❌ FAIL: Expected list, got {type(data)}")
                return False
                
            # Verify we have donations
            if len(data) == 0:
                print("❌ FAIL: No donations returned")
                return False
                
            # Verify each donation has required fields
            required_fields = ['id', 'intern_id', 'amount', 'donor_name', 'created_at']
            for i, donation in enumerate(data):
                missing_fields = [field for field in required_fields if field not in donation]
                if missing_fields:
                    print(f"❌ FAIL: Donation {i} missing fields: {missing_fields}")
                    return False
                    
                # Verify amount is a number
                if not isinstance(donation.get('amount'), (int, float)):
                    print(f"❌ FAIL: Donation {i} amount is not a number: {donation.get('amount')}")
                    return False
                    
                # Verify donor_name is not empty
                if not donation.get('donor_name'):
                    print(f"❌ FAIL: Donation {i} has empty donor_name")
                    return False
                    
            print(f"✅ PASS: Recent donations endpoint working correctly ({len(data)} donations)")
            return True
        else:
            print(f"❌ FAIL: HTTP {response.status_code} - {response.text}")
            return False
            
    except requests.exceptions.RequestException as e:
        print(f"❌ FAIL: Request failed - {str(e)}")
        return False
    except Exception as e:
        print(f"❌ FAIL: Unexpected error - {str(e)}")
        return False

def main():
    """Run all backend tests"""
    print("🚀 Starting Backend API Tests for Intern Portal")
    print(f"Backend URL: {BACKEND_URL}")
    
    tests = [
        ("Demo Intern Endpoint", test_demo_intern_endpoint),
        ("Auth Login Endpoint", test_auth_login_endpoint),
        ("Auth Signup Endpoint", test_auth_signup_endpoint),
        ("Rewards Endpoint", test_rewards_endpoint),
        ("Recent Donations Endpoint", test_recent_donations_endpoint)
    ]
    
    results = []
    
    for test_name, test_func in tests:
        try:
            result = test_func()
            results.append((test_name, result))
        except Exception as e:
            print(f"❌ FAIL: {test_name} - Unexpected error: {str(e)}")
            results.append((test_name, False))
    
    # Summary
    print("\n" + "="*50)
    print("📊 TEST SUMMARY")
    print("="*50)
    
    passed = 0
    failed = 0
    
    for test_name, result in results:
        status = "✅ PASS" if result else "❌ FAIL"
        print(f"{status}: {test_name}")
        if result:
            passed += 1
        else:
            failed += 1
    
    print(f"\nTotal: {len(results)} tests")
    print(f"Passed: {passed}")
    print(f"Failed: {failed}")
    
    if failed == 0:
        print("\n🎉 All backend tests passed!")
        return 0
    else:
        print(f"\n⚠️  {failed} backend tests failed!")
        return 1

if __name__ == "__main__":
    sys.exit(main())