import requests

def main():
    try:
        # Get the latest 5 CVEs from the NVD (National Vulnerability Database)
        url = "https://services.nvd.nist.gov/rest/json/cves/2.0?resultsPerPage=10"
        response = requests.get(url, timeout=5)
        response.raise_for_status()
        data = response.json()
    except requests.RequestException as e:
        print("Request failed:", e)
        return

    # Check if the response contains vulnerabilities
    if "vulnerabilities" not in data:
        print("Unexpected response format.")
        return

    # Loop through each CVE item
    for item in data["vulnerabilities"]:
        cve = item["cve"]
        cve_id = cve.get("id", "N/A")

        # Some CVEs may have multiple descriptions; take the first one
        desc = cve["descriptions"][0]["value"] if cve.get("descriptions") else "No description available."

        print(f"Vuln Num: {cve_id}")
        print(f"Description: {desc}\n")

if __name__ == "__main__":
    main()
