terraform {
  required_providers {
    azurerm = {
      source  = "hashicorp/azurerm"
      version = "~>4.40"
    }
  }
}



provider "azurerm" {
  features {}
  subscription_id = "8dc45c97-79df-4c6c-b1e1-77752fbcfcbd"

}