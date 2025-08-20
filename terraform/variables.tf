variable "resource_group_name" {
  default = "tf-storage-rg"
}

variable "location" {
  default = "EastUS"
}

variable "storage_account_name" {
  default = "calcstoragetf123"  # must be globally unique
}
